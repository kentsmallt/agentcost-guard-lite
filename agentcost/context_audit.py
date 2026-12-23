"""Static context audit: measure the always-loaded instruction tax of a repo.

Every line of CLAUDE.md, AGENTS.md, .cursorrules, always-applied Cursor rules,
copilot-instructions and similar files is re-sent to the model on every turn of
every session. This module finds those files, counts their tokens, flags bloat,
duplicates across files, secrets accidentally pasted into instructions, and
estimates the per-session cost of carrying them.
"""
from __future__ import annotations

import glob
import hashlib
import json
import os
import re
from typing import Dict, List, Optional, Tuple

from .pricing import PriceTable, load_prices
from .tokens import get_counter

# (glob relative to repo root, kind, default scope)
REPO_PATTERNS: List[Tuple[str, str, str]] = [
    ("CLAUDE.md", "claude", "always"),
    (".claude/CLAUDE.md", "claude", "always"),
    ("CLAUDE.local.md", "claude-local", "always"),
    ("AGENTS.md", "agents", "always"),
    ("AGENT.md", "agents", "always"),
    ("GEMINI.md", "gemini", "always"),
    (".cursorrules", "cursor", "always"),
    (".windsurfrules", "windsurf", "always"),
    (".github/copilot-instructions.md", "copilot", "always"),
    (".cursor/rules/**/*.mdc", "cursor-rule", "rule"),
    (".cursor/rules/*.mdc", "cursor-rule", "rule"),
    (".claude/rules/**/*.md", "claude-rule", "rule"),
    (".claude/skills/**/SKILL.md", "skill", "on-demand"),
    (".agents/skills/**/SKILL.md", "skill", "on-demand"),
    (".cursor/skills/**/SKILL.md", "skill", "on-demand"),
]
HOME_PATTERNS: List[Tuple[str, str, str]] = [
    (".claude/CLAUDE.md", "claude-global", "always"),
    (".codex/AGENTS.md", "agents-global", "always"),
    (".gemini/GEMINI.md", "gemini-global", "always"),
]

LINE_BUDGET = 200
TOKEN_BUDGET = 4000

SECRET_PATTERNS = [
    ("anthropic/openai-style key", re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}")),
    ("github token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|\bgithub_pat_[A-Za-z0-9_]{30,}")),
    ("aws access key id", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("google api key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}")),
    ("private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("generic secret assignment", re.compile(r"(?i)\b(?:api[_-]?key|secret|password|passwd|token)\b\s*[:=]\s*['\"]?[A-Za-z0-9_\-\/+]{16,}")),
]

RESTATING_HINTS = [
    (re.compile(r"(?i)\b(indent(ation)?|tabs?|spaces)\b.*\b(\d)\s*(spaces|tabs)?\b"), "formatting rule (enforce with a formatter/linter instead)"),
    (re.compile(r"(?i)\b(run|use)\s+`?(npm|pnpm|yarn|pytest|ruff|eslint|black|mypy|cargo|go test)\b"), "command the agent can read from package.json/Makefile/CI"),
    (re.compile(r"(?i)\b(never|do not|don't)\s+(commit|push)\b.*\b(main|master)\b"), "policy enforceable by branch protection"),
]


def _read(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


def parse_frontmatter(text: str) -> Tuple[Dict[str, str], str]:
    """Minimal YAML front-matter reader (flat key: value only)."""
    if not text.startswith("---"):
        return {}, text
    lines = text.splitlines()
    meta: Dict[str, str] = {}
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            for ln in lines[1:i]:
                if ":" in ln:
                    k, v = ln.split(":", 1)
                    meta[k.strip()] = v.strip().strip("'\"")
            return meta, "\n".join(lines[i + 1:])
    return {}, text


def _scope_for_rule(text: str) -> str:
    meta, _ = parse_frontmatter(text)
    always = meta.get("alwaysApply", "").lower()
    if always == "true":
        return "always"
    if meta.get("globs") or meta.get("paths"):
        return "scoped"
    return "on-demand"


def discover(root: str, include_home: bool = False, home: Optional[str] = None) -> List[dict]:
    found: List[dict] = []
    seen = set()

    def add(path: str, kind: str, scope: str, label: str):
        rp = os.path.realpath(path)
        if rp in seen or not os.path.isfile(path):
            return
        seen.add(rp)
        text = _read(path)
        if scope == "rule":
            scope = _scope_for_rule(text)
        found.append({"path": path, "label": label, "kind": kind, "scope": scope, "text": text})

    for pat, kind, scope in REPO_PATTERNS:
        for p in sorted(glob.glob(os.path.join(root, pat), recursive=True)):
            add(p, kind, scope, os.path.relpath(p, root))
    # nested AGENTS.md / CLAUDE.md in monorepo sub-packages (loaded when working there)
    for name, kind in (("AGENTS.md", "agents-nested"), ("CLAUDE.md", "claude-nested")):
        for p in sorted(glob.glob(os.path.join(root, "**", name), recursive=True)):
            rel = os.path.relpath(p, root)
            if os.sep + "node_modules" + os.sep in os.sep + rel or rel.startswith(".git" + os.sep):
                continue
            if os.path.dirname(rel) == "":
                continue
            add(p, kind, "nested", rel)
    if include_home:
        h = home or os.path.expanduser("~")
        for pat, kind, scope in HOME_PATTERNS:
            add(os.path.join(h, pat), kind, scope, "~/" + pat)
    return found


def _paragraphs(text: str) -> List[str]:
    _, body = parse_frontmatter(text)
    out = []
    for para in re.split(r"\n\s*\n", body):
        norm = re.sub(r"\s+", " ", para).strip().lower()
        if len(norm) >= 80:
            out.append(norm)
    return out


def _sections(text: str, count) -> List[dict]:
    _, body = parse_frontmatter(text)
    sections: List[dict] = []
    cur = {"heading": "(top)", "lines": []}
    in_code = False
    for ln in body.splitlines():
        if ln.strip().startswith("```"):
            in_code = not in_code
        if not in_code and re.match(r"^#{1,6}\s+\S", ln):
            sections.append(cur)
            cur = {"heading": ln.strip().lstrip("#").strip(), "lines": []}
            continue
        cur["lines"].append(ln)
    sections.append(cur)
    res = []
    for s in sections:
        t = "\n".join(s["lines"])
        res.append({"heading": s["heading"], "tokens": count(t), "lines": len(s["lines"])})
    return sorted(res, key=lambda x: -x["tokens"])


def _find_secrets(text: str) -> List[dict]:
    hits = []
    for i, ln in enumerate(text.splitlines(), 1):
        for label, rx in SECRET_PATTERNS:
            m = rx.search(ln)
            if m:
                val = m.group(0)
                red = val[:6] + "…" + f" ({len(val)} chars)"
                hits.append({"line": i, "type": label, "redacted": red})
                break
    return hits


def _hints(text: str) -> List[dict]:
    out = []
    for i, ln in enumerate(text.splitlines(), 1):
        for rx, why in RESTATING_HINTS:
            if rx.search(ln):
                out.append({"line": i, "hint": why, "text": ln.strip()[:120]})
                break
    return out[:10]


def audit(root: str, model: str = "claude-sonnet-5-5", turns: int = 100,
          include_home: bool = False, prices: Optional[str] = None,
          line_budget: int = LINE_BUDGET, token_budget: int = TOKEN_BUDGET) -> dict:
    count, counter_name = get_counter()
    table: PriceTable = load_prices(prices)
    canon, row, how = table.resolve(model)
    files = discover(root, include_home=include_home)

    para_index: Dict[str, List[str]] = {}
    for f in files:
        for p in set(_paragraphs(f["text"])):
            para_index.setdefault(hashlib.sha1(p.encode()).hexdigest(), []).append(f["label"])

    results = []
    for f in files:
        text = f["text"]
        toks = count(text)
        nlines = text.count("\n") + (0 if text.endswith("\n") or not text else 1)
        dups = []
        for p in set(_paragraphs(text)):
            others = [x for x in para_index[hashlib.sha1(p.encode()).hexdigest()] if x != f["label"]]
            if others:
                dups.append({"tokens": count(p), "also_in": sorted(others), "preview": p[:90]})
        flags = []
        if f["scope"] in ("always", "nested") or f["scope"] == "always":
            if nlines > line_budget:
                flags.append(f"over {line_budget} lines")
            if toks > token_budget:
                flags.append(f"over {token_budget:,} tokens")
        if dups:
            flags.append(f"{len(dups)} duplicated paragraph(s)")
        secrets = _find_secrets(text)
        if secrets:
            flags.append(f"{len(secrets)} possible secret(s)")
        results.append({
            "file": f["label"], "kind": f["kind"], "scope": f["scope"],
            "lines": nlines, "tokens": toks, "flags": flags,
            "duplicates": sorted(dups, key=lambda d: -d["tokens"]),
            "secrets": secrets,
            "largest_sections": _sections(text, count)[:5],
            "move_to_tooling_hints": _hints(text),
        })

    always = [r for r in results if r["scope"] == "always"]
    always_tokens = sum(r["tokens"] for r in always)
    dup_tokens = 0
    seen_dup = set()
    for r in always:
        for d in r["duplicates"]:
            key = d["preview"]
            if key not in seen_dup:
                seen_dup.add(key)
                dup_tokens += d["tokens"] * (len(d["also_in"]))  # extra copies

    cost = None
    if row:
        per_m = 1_000_000
        uncached_turn = always_tokens * row["input"] / per_m
        cached_turn = always_tokens * row["cache_read"] / per_m
        first_turn = always_tokens * row["cache_write_5m"] / per_m
        cost = {
            "model": canon, "price_match": how, "prices_as_of": table.as_of,
            "turns_assumed": turns,
            "per_turn_if_uncached_usd": round(uncached_turn, 6),
            "per_turn_if_cache_read_usd": round(cached_turn, 6),
            "session_cached_usd": round(first_turn + max(turns - 1, 0) * cached_turn, 4),
            "session_uncached_usd": round(turns * uncached_turn, 4),
            "note": "Static instruction tokens only. Subscription plans are limited by usage quotas, not billed per token; there the same tokens consume your quota and crowd the context.",
        }
    return {
        "root": os.path.abspath(root),
        "token_counter": counter_name,
        "files": sorted(results, key=lambda r: -r["tokens"]),
        "always_loaded_files": len(always),
        "always_loaded_tokens": always_tokens,
        "duplicated_tokens_across_always_loaded": dup_tokens,
        "on_demand_tokens": sum(r["tokens"] for r in results if r["scope"] in ("on-demand", "scoped")),
        "nested_tokens": sum(r["tokens"] for r in results if r["scope"] == "nested"),
        "budget": {"lines": line_budget, "tokens": token_budget},
        "cost": cost,
    }


def format_report(rep: dict) -> str:
    L = []
    L.append(f"AgentCost Guard — static context audit: {rep['root']}")
    L.append(f"Token counter: {rep['token_counter']}")
    L.append("")
    if not rep["files"]:
        L.append("No agent instruction files found (CLAUDE.md, AGENTS.md, .cursorrules, .cursor/rules, ...).")
        return "\n".join(L)
    L.append(f"{'TOKENS':>8} {'LINES':>6}  {'SCOPE':<9} FILE")
    for r in rep["files"]:
        L.append(f"{r['tokens']:>8,} {r['lines']:>6,}  {r['scope']:<9} {r['file']}")
        for fl in r["flags"]:
            L.append(f"{'':>8} {'':>6}  {'':<9}   ! {fl}")
    L.append("")
    L.append(f"Always-loaded startup tax: {rep['always_loaded_tokens']:,} tokens across {rep['always_loaded_files']} file(s), re-sent on EVERY turn.")
    if rep["duplicated_tokens_across_always_loaded"]:
        L.append(f"Duplicated across always-loaded files: ~{rep['duplicated_tokens_across_always_loaded']:,} tokens of repeated paragraphs.")
    if rep["on_demand_tokens"]:
        L.append(f"On-demand / scoped (only loaded when relevant): {rep['on_demand_tokens']:,} tokens.")
    if rep["nested_tokens"]:
        L.append(f"Nested package instruction files: {rep['nested_tokens']:,} tokens.")
    c = rep.get("cost")
    if c:
        L.append("")
        L.append(f"Cost of the startup tax on {c['model']} (prices as of {c['prices_as_of']}):")
        L.append(f"  per turn uncached : ${c['per_turn_if_uncached_usd']:.5f}")
        L.append(f"  per turn cached   : ${c['per_turn_if_cache_read_usd']:.5f}")
        L.append(f"  {c['turns_assumed']}-turn session  : ${c['session_cached_usd']:.4f} cached / ${c['session_uncached_usd']:.4f} uncached")
    big = [r for r in rep["files"] if r["flags"]]
    if big:
        L.append("")
        L.append("Where to cut (largest sections in flagged files):")
        for r in big:
            L.append(f"  {r['file']}")
            for s in r["largest_sections"][:3]:
                L.append(f"    - {s['tokens']:>6,} tok  {s['heading']}")
            for d in r["duplicates"][:3]:
                L.append(f"    - duplicate (~{d['tokens']} tok) also in {', '.join(d['also_in'])}: \"{d['preview'][:70]}...\"")
            for s in r["secrets"]:
                L.append(f"    - SECRET? line {s['line']}: {s['type']} {s['redacted']}  -> remove and rotate it")
            for h in r["move_to_tooling_hints"][:3]:
                L.append(f"    - line {h['line']}: {h['hint']}")
    L.append("")
    L.append("Scopes: always = loaded every turn; scoped = Cursor rule limited by globs; on-demand = skills/description-triggered; nested = package-level file.")
    return "\n".join(L)


def to_json(rep: dict) -> str:
    return json.dumps(rep, indent=2, ensure_ascii=False)
