"""Lite CLI: python3 -m agentcost audit [path]"""
from __future__ import annotations

import argparse
import sys
from typing import List, Optional

from . import __version__


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(prog="agentcost", description="AgentCost Guard Lite — audit always-loaded AI agent instruction files")
    p.add_argument("--version", action="version", version=f"agentcost-lite {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("audit", help="measure CLAUDE.md, AGENTS.md, Cursor rules, skills ...")
    s.add_argument("path", nargs="?", default=".")
    s.add_argument("--model", default="claude-sonnet-5-5")
    s.add_argument("--turns", type=int, default=100)
    s.add_argument("--include-home", action="store_true", help="also count ~/.claude/CLAUDE.md etc.")
    s.add_argument("--max-tokens", type=int, help="exit 1 if always-loaded tokens exceed this (CI gate)")
    s.add_argument("--json", action="store_true")
    s.add_argument("--prices")
    a = p.parse_args(argv)

    from .context_audit import audit, format_report, to_json
    rep = audit(a.path, model=a.model, turns=a.turns, include_home=a.include_home, prices=a.prices)
    print(to_json(rep) if a.json else format_report(rep))
    if a.max_tokens is not None and rep["always_loaded_tokens"] > a.max_tokens:
        print(f"FAIL: always-loaded startup tax {rep['always_loaded_tokens']:,} > budget {a.max_tokens:,}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
