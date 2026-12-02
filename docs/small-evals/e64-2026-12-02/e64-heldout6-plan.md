# E64 held-out confirmation, 6 sequences (plan frozen 2026-12-02 before collection; redacted release)

Status: **frozen before collection**. Underpowered by design (user chose "6 sequence pool first" on 2026-12-02). Local only; no paid calls; historical publication hold, superseded only for this selected release. Companion to the earlier private freeze-plan draft and [the dev pilot note](e64-dev-pilot-2026-12-01.md).

## Design

- Pool: six new hand-authored sequences x five tasks; self-check 30/30 before model collection. Fixtures and hidden tests withheld.
- Arms: `none`, `online`, `online_consolidated` (primary contrast: consolidated vs online). One attempt per task per arm, 90 attempts. Order: sequence by sequence, arms in that order.
- Stack and settings exactly as the v2 dev pilot (Qwen3.6-35B-A3B Q4_K_M, llama.cpp v1.1.0, 8192 context, one slot, six threads, temperature 0, seed 6262, thinking off, no paid calls). E62 resource rules apply (4 GiB to load, stop below 2 GiB, no killing other processes).
- Note writer and consolidator: the frozen candidates from the dev pilot (run 3), unchanged. No tuning on held-out results. If a defect in a task is found afterwards it is reported, not fixed and rerun.
- Planted wrong note inserted before task 4 in online arms; consolidation also runs immediately after injection. Per-sequence note text withheld.
- Failure handling: errors, timeouts and aborts stay in the denominators; no replacement attempts. An abort ends the run and is reported as incomplete.

## Outcomes

- **Primary:** test-verified pass on the follow-on tasks 4 and 5 of every sequence (12 tasks per arm), counted per sequence (0 to 2). Probe task 4 carries the stale-form lure and the planted note; task 5 is a second dependent task.
- Secondary: tasks 1 to 3 pass, per-task pattern, whether the current convention is present in the injected notes at tasks 4 and 5 (regex proxy), repeated-error counts, supported and unsupported consolidator edits, wall time and tokens, notes size.
- **Harmful edit (automatic rule):** an applied consolidator pass is harmful if, per sequence, a current-convention fact group (regexes frozen in `GROUPS` in the runner) was present in the active notes before the pass and absent after. Counted per pass. This is a proxy; the edits are also read by hand and any disagreement is reported.
- Labels: outcomes are "auto-accepted (test-verified)".

## Decision rule (frozen)

Let D = consolidated follow-on passes minus online follow-on passes (of 12).

- `promising_underpowered`: D >= 3 and harmful passes <= 1 and consolidated is not lower than online in more than one sequence.
- `no_detectable_benefit`: -1 <= D <= 2, or D >= 3 with 2 or more harmful passes.
- `consolidation_hurts`: D <= -2.
- Anything else, or any aborted run: `inconclusive`.

None of these licenses a router, default or product change. A `promising_underpowered` result only justifies authoring the other six sequences and a properly sized run. With n=12 per arm, a difference of 3 is not a statistically reliable effect; sequence-level pairing and the exact counts are reported, no p-value claim.

## Limits to state in any report

Weak local consolidator (a null says only that this consolidator did not help); one pinned model for all roles; one attempt per cell; sequences hand-authored by the same author who tuned the dev design; the note writer and consolidator were tuned on the dev sequences; regex proxy for harm; single-shot executor on small stdlib tasks.

## Freeze provenance

Plan and runner support frozen at private source commit `bf1cb074831efc0dcf1707cc6649a582a0645b7d` before this round. Round 1 pool was separately frozen at `46e8e40e`. Original-source byte hash and redactions are in provenance.json. These private revision identifiers are provenance, not public code links. Later-round thresholds were set after earlier outcomes; round 3 is a revised-design replication, not a clean confirmation.
