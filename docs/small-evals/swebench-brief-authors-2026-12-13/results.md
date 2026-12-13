# Results

| Arm | Passed of 27 | Mean turns | Passed of the 21 tasks without a verbatim gold line |
|---|---|---|---|
| none | 11 | 13.0 | 10 |
| self (Qwen4) | 16 | 7.6 | 13 |
| astra | 18 | 9.6 | 16 |
| sol | 14 | 7.6 | 13 |
| opus | 21 | 8.7 | 18 |
| vague (Opus, diagnosis only, added 2026-12-13) | 13 | 10.6 | 13 |

Sign tests (wins-losses, exact two-sided p, uncorrected) are in [analysis.json](analysis.json) and the README. Verbatim gold-line briefs: Opus 6 (django-12965, 14011, 14034, 15280, 16560, 16662; Opus passed 12965, 15280, 16662), Astra 1 (14011), Sol 0. Interpretation: a specific, prescriptive frontier brief helps the small model; the Opus-over-Astra gap (4-1) is not distinguishable from noise. Whether the lift comes from diagnosis or from named functions is untested. Vague arm: same author (claude-opus-5-5, medium effort), told to give diagnosis only with no function, class or attribute names and no plan steps (73-91 body words). Passed 13/27, vs none 6-4 (p=0.75), vs Opus 2-10 (p=0.039), vs self 4-7, vs Astra 3-8, vs Sol 4-5; uncorrected. Lexical check: 0 fences, 0 verbatim gold lines, 0 new-identifier hits. Caveats: briefs are concept-level, not blind (django-10554 names shared-versus-copied subqueries); django-14034's brief partly rests on the author's recall of the real fix.
