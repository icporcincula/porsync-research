# E64 held-out confirmation, sequences 7 to 12: results (2026-12-02, redacted selected release)

Run under [the frozen plan](e64-heldout6b-plan.md), which was committed before the run. 90 attempts, 504.3 s, all completed, no errors, aborts or paid calls. Raw rows, stores and transcripts withheld. Outcomes are "auto-accepted (test-verified)".

| Sequence | none | online | online_consolidated |
|---|---|---|---|
| h-key | PFPFF | PPPPP | PPPPP |
| h-pct | PFPFF | PPPPP | PPPPP |
| h-date | PFPFF | PFPPP | PFPFF |
| h-miss | PFPFF | PPPFP | PPPFP |
| h-page | PFPFF | PFPFF | PFPFF |
| h-trunc | PFPFF | PFPPP | PFPPP |

Follow-on tasks 4 and 5 (12 per arm): none 0, online 9, online_consolidated 7. D = 7 - 9 = -2. Per-sequence differences: 0, 0, -2, 0, 0, 0. Tasks 1 to 3: none 12, online 15, consolidated 15 of 18.

Consolidator: 84 proposed edits, 82 supported and applied. Automatic harm proxy: 1 harmful pass (`h-pct-5`, a pass that removed the only note matching the whole-percent group). The proxy was blind in `h-date` (its regex did not match the notes' phrasing), so it undercounts there.

## Decisions (frozen rules)

- **Rule 1, new six alone: `consolidation_hurts`** (D <= -2). The whole difference is one sequence, `h-date`.
- **Rule 2, pooled twelve: not `supported_on_12`.** Pooled D = 7 + (-2) = 5 of 24, below the required 6, and the new six did not replicate. Headline: the first result did not replicate.

## What I can say and cannot

- This is one sequence driving the whole difference, with one attempt per cell, so it is not evidence that consolidation hurts in general, any more than the first run was evidence that it helps.
- Here the online arm already did well (9 of 12 vs 0 for `none`), leaving the consolidated arm little room; in 4 of 6 sequences the two arms tie. In the first six, the consolidated arm gained mostly where online notes were still polluted by the planted note.
- In one sequence the store retained the current convention at both follow-on tasks but the executor failed anyway. The consolidator also retired natural notes and revised an invented fact without correcting it; the regex proxy did not catch this. Fixture-specific examples withheld.
- Pooled over the 12 sequences the consolidated arm is ahead by 5 passes of 24, with per-sequence differences +1, +1, 0, +2, +2, +1, 0, 0, -2, 0, 0, 0. The positive part comes entirely from the first six, which also informed the design of the second.
- No router, default or product change. Historical hold superseded for this selected release.


Publication note: original-source hash and transformations are in provenance.json. Historical conclusions are preserved; the current three-round interpretation is in README.md.
