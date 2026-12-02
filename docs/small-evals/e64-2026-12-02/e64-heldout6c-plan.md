# E64 round 3: sequences 13 to 18 with a revised consolidator rule (plan frozen 2026-12-02 before collection; redacted release)

Status: **frozen before collection**. Follows [the edit audit](e64-edit-audit-2026-12-02.md) of runs 1 and 2 (`promising_underpowered`, then not replicated; pooled 5 of 24).

## What changed, and what did not

- **Changed (one thing): the consolidator's support gate.** An edit is applied only if (a) the quote is at least 20 characters and a literal substring of a task statement (README quotes no longer count), (b) that task statement starts with "Convention change", and (c) the edited note shares at least one content word (4+ letters, small stoplist in the private runner) with that statement. Code: `RULE3`, `relevant()`, enabled only by `run --heldout6c`; the earlier modes are unchanged.
- **Unchanged:** the consolidator prompt, note writer, executor, arms, settings (8192 ctx, 6 threads, 1 slot, temp 0, seed 6262, thinking off), resource rules, outcome definition ("auto-accepted (test-verified)"), harm proxy design, and one attempt per cell.
- **New pool:** six new sequences x five tasks, built from one parametric builder; self-check 30/30 before any model run. Authored after seeing rounds 1 and 2, so new but not independent of the design.
- Runner and output stores withheld; 90 attempts. Planted wrong notes and harm fact regexes were committed before collection.

## Decision rule (frozen)

D = consolidated minus online follow-on passes (tasks 4 and 5, 12 per arm).

- `rule_helps`: D >= 3, harmful passes <= 1, consolidated below online in at most one sequence.
- `no_detectable_benefit`: -1 <= D <= 2 (or D >= 3 with 2+ harmful passes).
- `consolidation_hurts`: D <= -2.
- otherwise `inconclusive`.

**Consequence, fixed in advance:** only `rule_helps` keeps E64 open (a larger run would still need a separate go). Any other outcome closes E64 as a mixed local result and work moves to E62. Nothing here licenses a router, default or product change, and this historical plan predates the selected publication. Per-sequence differences and the count of edits blocked by the new rule are reported.

## Limits

One attempt per cell; six sequences cannot give a precise estimate (pooled sd about 1.0). The same author wrote all three batches. The new gate may block useful edits as well as bad ones; the report counts blocked edits by category.

## Freeze provenance

Plan and runner support frozen at private source commit `2d3e11e2acebff700080b76b713535ee3c06d6d1` before this round. Round 1 pool was separately frozen at `46e8e40e`. Original-source byte hash and redactions are in provenance.json. These private revision identifiers are provenance, not public code links. Later-round thresholds were set after earlier outcomes; round 3 is a revised-design replication, not a clean confirmation.
