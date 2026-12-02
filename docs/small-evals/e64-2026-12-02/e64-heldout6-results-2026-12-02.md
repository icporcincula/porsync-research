# E64 held-out confirmation, 6 sequences: results (2026-12-02, redacted selected release)

Run under [the frozen plan](e64-heldout6-plan.md) (commit before the run: pool `46e8e40e`, plan and runner support in the next commit). 90 attempts, 493.5 s, all completed, no aborts, no errors, no paid calls. Raw rows, stores and transcripts withheld. Outcomes are "auto-accepted (test-verified)".

Pattern per sequence, tasks 1 to 5 (P pass, F fail); last column = current convention present in injected notes at each task (regex proxy):

| Sequence | none | online | online_consolidated |
|---|---|---|---|
| h-money | PFPFF | PFPFP | PFPPP |
| h-ids | PFPFF | PFPFP | PFPPP |
| h-logs | PPPFF | PPPFF | PPPFF |
| h-valid | PFPFF | PPPFF | PPPPP |
| h-rank | PPPFF | PPPFF | PPPPP |
| h-units | PPPFP | PFPFF | PFPFP |

Primary (follow-on tasks 4 and 5, 12 per arm): none 1, online 2, online_consolidated 9. D = 9 - 2 = 7. Tasks 1 to 3: none 14, online 15, consolidated 15 of 18.

Consolidator: 69 proposed edits, all supported by the quote rule and applied. Harmful passes by the frozen automatic proxy: 0.

## Decision (frozen rule): `promising_underpowered`

D >= 3, harmful passes 0 (<= 1), and consolidated is never below online in any sequence (equal in h-logs). It is not an effect estimate: 12 follow-on tasks per arm, one attempt per cell, six sequences.

## Caveats (state in any report)

- Weak local consolidator, one pinned model for all roles; single-shot executor; hand-authored sequences by the author who tuned the dev design and the note writer and consolidator on dev sequences.
- The online arm barely beats `none` (2 vs 1), so most of the gap is the consolidated arm passing probe tasks after the planted wrong note and the stale convention were corrected; that is the mechanism being tested, but it is one mechanism on six task families.
- h-units is the one sequence where `none` did best (PPPFP) and both online arms did worse early (task 2 failed), so memory also cost something there; not investigated.
- Harm is a regex proxy on current-convention facts. The 69 applied edits have not been read by hand; do that before any claim about safety.
- Whether the effect comes from correcting the planted notes or from the supersession handling is not separated here.
- No router, default or product change is licensed. Historical hold superseded for this selected release.


Publication note: original-source hash and transformations are in provenance.json. Historical conclusions are preserved; the current three-round interpretation is in README.md.
