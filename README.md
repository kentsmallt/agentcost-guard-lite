# AgentCost Guard Lite — AI agent instruction-file token audit

**Measure the "startup tax" your coding agent pays on every turn.** Every line of `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, always-on Cursor rules and Copilot instructions is re-sent to the model on every turn of every session. This free, zero-dependency CLI finds those files, counts their tokens, and tells you where to cut.

![AgentCost Guard Kit](docs/agentcost-guard-kit-cover.png)

## What it checks

- **Always-loaded vs scoped vs on-demand**: Cursor `.mdc` rules are split by `alwaysApply` / `globs`; skills are counted as on-demand.
- **Bloat flags**: always-loaded files over 200 lines or 4,000 tokens.
- **Duplicates across files**: paragraphs repeated in e.g. both `CLAUDE.md` and `AGENTS.md`.
- **Secrets in instruction files**: API keys / tokens are detected and shown **redacted**.
- **Where to cut**: the largest sections of each flagged file, plus hints for rules a linter, formatter or branch protection could enforce instead.
- **Cost estimate**: per-turn and per-session cost of the startup tax from a dated, editable price table (`agentcost/prices.json`).
- **CI gate**: `--max-tokens N` exits 1 when the startup tax grows past your budget.

## Quickstart

```bash
git clone https://github.com/kentsmallt/agentcost-guard-lite.git
cd agentcost-guard-lite

python3 -m agentcost audit /path/to/your/repo          # Python 3.9+, standard library only
python3 -m agentcost audit . --include-home            # also count ~/.claude/CLAUDE.md, ~/.codex/AGENTS.md
python3 -m agentcost audit . --model claude-opus-5-5 --turns 150
python3 -m agentcost audit . --json                    # machine-readable
python3 -m agentcost audit . --max-tokens 4000         # CI gate

python3 -m unittest discover -s tests -v               # 10 tests
```

Optional: `pip install tiktoken` for exact `o200k_base` counts. Without it, a built-in estimator is used and the report says so.

## Sample output (bundled synthetic `examples/sample_repo`)

```text
AgentCost Guard — static context audit: examples/sample_repo
Token counter: tiktoken/o200k_base

  TOKENS  LINES  SCOPE     FILE
   4,196    106  always    CLAUDE.md
                             ! over 4,000 tokens
                             ! 1 duplicated paragraph(s)
                             ! 1 possible secret(s)
     523     29  scoped    .cursor/rules/sql.mdc
     482     23  on-demand .claude/skills/release-notes/SKILL.md
      90      9  always    AGENTS.md
                             ! 1 duplicated paragraph(s)
      33      7  always    .cursor/rules/global.mdc
      29      2  nested    packages/api/AGENTS.md

Always-loaded startup tax: 4,319 tokens across 3 file(s), re-sent on EVERY turn.
Duplicated across always-loaded files: ~45 tokens of repeated paragraphs.
On-demand / scoped (only loaded when relevant): 1,005 tokens.
Nested package instruction files: 29 tokens.

Cost of the startup tax on claude-sonnet-5-5 (prices as of 2026-12-23):
  per turn uncached : $0.00864
  per turn cached   : $0.00043
  100-turn session  : $0.0536 cached / $0.8638 uncached

Where to cut (largest sections in flagged files):
  CLAUDE.md
    -  1,960 tok  Architecture
    -  1,440 tok  Coding conventions
    -    564 tok  Debugging history (kept for reference)
    - duplicate (~45 tok) also in AGENTS.md: "always run the full test suite with `npm run test` and the linter with..."
    - SECRET? line 106: anthropic/openai-style key sk-ant… (54 chars)  -> remove and rotate it
    - line 7: policy enforceable by branch protection
    - line 89: policy enforceable by branch protection
  AGENTS.md
    -     46 tok  AGENTS.md
    -     18 tok  Testing
    -     16 tok  Style
    - duplicate (~45 tok) also in CLAUDE.md: "always run the full test suite with `npm run test` and the linter with..."
    - line 3: policy enforceable by branch protection

Scopes: always = loaded every turn; scoped = Cursor rule limited by globs; on-demand = skills/description-triggered; nested = package-level file.
```

## Privacy

Runs 100% locally with the Python standard library. No network calls (checked by the tests), no API keys.

## Full kit: session cost, prompt-cache and budget guardrails

The lite edition audits **static instruction files**. The full **AgentCost Guard Kit** adds:

| Feature | Lite | Starter | Pro |
|---|:-:|:-:|:-:|
| Instruction-file audit (bloat, duplicates, secrets, CI gate) | ✅ | ✅ | ✅ |
| Claude Code session-log cost & cache report (deduplicated per response, resumed sessions handled) | | ✅ | ✅ |
| `BudgetGuard` dollar + step cap for your own agent loops | | ✅ | ✅ |
| Codex CLI rollout analysis | | | ✅ |
| Prompt-cache TTL advisor (no cache vs 5-minute vs 1-hour) | | | ✅ |
| Claude Code hook that flags oversized tool outputs | | | ✅ |
| GitHub Actions context-budget workflow + agent skill | | | ✅ |

➡️ **AgentCost Guard Kit on Gumroad:** https://nutty230.gumroad.com/l/agentcost-guard-kit

See also [docs/PLAYBOOK.md](docs/PLAYBOOK.md) for a ranked list of cost-cutting levers.

## License

MIT — see [LICENSE](LICENSE). Not affiliated with Anthropic, OpenAI or Google. Cost figures are estimates from list prices.

## More Zero-Dependency DevSecOps & AI Kits

Browse the full collection on the **[DevSecOps & AI Agent Kits hub](https://kentsmallt.github.io/devsecops-kits/)** or in the [Gumroad store](https://nutty230.gumroad.com):

- [AgentCost Guard Kit](https://nutty230.gumroad.com/l/agentcost-guard-kit) - audit always-loaded AI agent instruction files and their per-turn token cost (free lite: [agentcost-guard-lite](https://github.com/kentsmallt/agentcost-guard-lite))
- [MCP Guard Kit](https://nutty230.gumroad.com/l/mcp-guard-kit) - security scanner for MCP configs and tool manifests (free lite: [mcp-guard-lite](https://github.com/kentsmallt/mcp-guard-lite))
- [RulesGuard Kit](https://nutty230.gumroad.com/l/rulesguard-kit) - AI coding rules linter with CI regression gates (free lite: [rulesguard-lite](https://github.com/kentsmallt/rulesguard-lite))
- [MTF Regime-Adaptive MACD + ADX Quant Suite](https://nutty230.gumroad.com/l/mtf-regime-macd-adx-quant-suite) - multi-timeframe regime scanner with backtester (free lite: [adaptive-macd-adx-mtf](https://github.com/kentsmallt/adaptive-macd-adx-mtf))
- [Polymarket Edge Kit](https://nutty230.gumroad.com/l/polymarket-edge-kit) - Polymarket spread, order-book and NegRisk parity tools
