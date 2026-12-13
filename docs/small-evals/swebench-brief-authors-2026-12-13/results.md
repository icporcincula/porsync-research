# Results

| Arm | Passed of 27 | Mean turns | Passed of the 21 tasks without a verbatim gold line |
|---|---|---|---|
| none | 11 | 13.0 | 10 |
| self (Qwen4) | 16 | 7.6 | 13 |
| astra | 18 | 9.6 | 16 |
| sol | 14 | 7.6 | 13 |
| opus | 21 | 8.7 | 18 |

Sign tests (wins-losses, exact two-sided p, uncorrected) are in [analysis.json](analysis.json) and the README. Verbatim gold-line briefs: Opus 6 (django-12965, 14011, 14034, 15280, 16560, 16662; Opus passed 12965, 15280, 16662), Astra 1 (14011), Sol 0. Interpretation: a specific, prescriptive frontier brief helps the small model; the Opus-over-Astra gap (4-1) is not distinguishable from noise. Whether the lift comes from diagnosis or from named functions is untested.
