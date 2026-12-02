# E64 round 3, sequences 13 to 18 with the revised consolidator rule: results (2026-12-02, redacted selected release)

Run under [the frozen plan](e64-heldout6c-plan.md) (committed `2d3e11e2` before the run). 90 attempts, 550 s, all completed, no errors, aborts or paid calls. Raw rows, stores and transcripts withheld. Outcomes are "auto-accepted (test-verified)".

| Sequence | none | online | online_consolidated |
|---|---|---|---|
| h-phone | PPPFF | PPPPP | PPPPP |
| h-bytes | PPPFF | PFPPF | PFPFP |
| h-sep | PFPFF | PPPPP | PPPPP |
| h-sign | FFPFF | FPPPP | FPPPP |
| h-flag | PPPFF | PPPPP | PPPPF |
| h-time | PPPFF | PPPPP | PPPPP |

Follow-on tasks 4 and 5 (12 per arm): none 0, online 11, online_consolidated 10. D = -1. Per-sequence differences: 0, 0, 0, 0, -1, 0. Tasks 1 to 3: none 15, online 16, consolidated 16 of 18.

Consolidator under the new gate: 82 edits proposed, 40 applied (31 on natural notes, 9 on planted notes), 42 blocked (all on natural notes). Automatic harm proxy: 0 harmful passes. The current convention was in the injected notes at every follow-on task in both online arms (12 of 12 each).

## Decision (frozen rule)

**`no_detectable_benefit`** (-1 <= D <= 2). By the pre-registered consequence, E64 closes here as a mixed local result and work moves to E62.

## Reading

- The revised gate did what it was meant to: it blocked about half the proposed edits (all on natural notes), the planted notes were still corrected (9 applied), and no harm was detected. It did not produce a benefit.
- The online arm was near ceiling (11 of 12 vs 0 for no memory), so there was almost no room for consolidation to help; the single difference is one h-flag attempt. The executor mostly ignored or overrode the planted wrong note, as in the development pilots.
- Across the three batches (18 sequences, three designs of the same task family, one author) the consolidated-minus-online differences are +7, -2, -1 follow-on passes per 12 (sum +4 of 36). The only positive batch is the first, whose design the later two did not reproduce. Honest summary: no replicated benefit of consolidation over plain online notes for this model and task family; a large benefit is ruled out at this size, a small one is not.
- Limits: one attempt per cell, one author, one model, single-shot tasks with a ceiling, a regex harm proxy that is a lower bound.

Closed 2026-12-02. No router, default or product change. Selected publication now authorized.


Publication note: original-source hash and transformations are in provenance.json. Historical conclusions are preserved; the current three-round interpretation is in README.md.
