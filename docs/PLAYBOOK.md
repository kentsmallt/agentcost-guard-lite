# Cost-cutting playbook (ranked by typical impact)

1. **Keep big tool output out of context.** A 8,000-token test log is re-read on
   every later turn. Pipe through `grep`/`head`, read line ranges, or write to a
   file and search it. Pro ships `hooks/tool_output_guard.py` that reminds the
   agent when a result is too big.
2. **Shrink always-loaded instructions.** Every line of CLAUDE.md / AGENTS.md /
   always-on Cursor rules is paid on every turn. Run `agentcost audit`, cut the
   largest sections, remove duplicated paragraphs, and enforce mechanical rules
   with linters and tests. Keep long procedures in on-demand skills.
3. **Protect the prompt cache.** Keep the prefix stable: no timestamps, random
   ids or reordered tool lists near the top; do not edit instruction files
   mid-session; avoid switching models mid-session (caches are per model).
4. **Match cache TTL to your rhythm.** Fast agent turns keep the 5-minute cache
   warm. Human-paced sessions with 5–60 minute gaps pay repeated re-writes; the
   1-hour cache can be cheaper there (Pro: `agentcost cache`).
5. **Compact or restart long sessions.** Context grows with every step and is
   re-sent every step, so cost grows roughly with the square of steps in a loop.
6. **Cap runaway loops.** Use `BudgetGuard` (dollar cap + step cap) in your own
   agent code, and set provider-side spend limits as a backstop.
7. **Use cheaper models for routine turns** (search, small edits) and keep the
   stronger model for hard reasoning.
