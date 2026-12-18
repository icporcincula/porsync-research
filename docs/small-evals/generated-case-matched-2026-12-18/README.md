# Fresh matched benchmark: stock v5 vs fixed generated verification — 18 December 2026

Twelve new deterministic tasks, 24 sequential slots, one sample per arm, no reruns. The protocol was frozen and committed privately before any scored attempt: [PROTOCOL.md](PROTOCOL.md), [freeze.json](freeze.json). All 24 slots completed, with no transport retries, request errors, missing usage records or deadline stops.

| | Stock v5 | Generated (fixed gate) |
|---|---|---|
| Candidate passes (independent Docker scoring) | 11/12 | 10/12 |
| Returned repairs (pass + done + non-empty diff) | 11/12 | 8/12 |
| False completions (done but failing) | 1 (sentence) | 0 |
| Status | done 12 | done 8, blocked/unverified 3, error 1 |
| Hidden assertions passed | 49/52 | 47/52 |
| Bounded corrections / case regenerations | 0 / 0 | 3 / 1 |
| Requests; prompt / completion / cached tokens | 55; 144,421 / 6,797 / 112,671 | 75; 190,973 / 9,099 / 146,298 |
| Of which case generation | — | 13 requests; 12,885 / 377 |
| Wall / request seconds (sum) | 95.5 / 51.6 | 135.2 / 71.0 |

Paired candidate pass: both 10, stock-only 1 (rle), generated-only 0, neither 1 (sentence); exact McNemar p = 1.0. Paired returned repair: both 8, stock-only 3 (hexcolor, mask, rle), generated-only 0, neither 1; p = 0.25. n = 12, exploratory. No superiority, equivalence or real-repository claim.

## What the gate did (pre-specified Docker adjudication of every case)

Of the 12 final cases, 8 were valid, meaning the trusted reference produced `expected` exactly. All 13 generated responses passed the product's data rules. None was source code, oversized or contained surrogates; in the pilot, 3 of 10 had been source code.

- **Correct accepts, 7** (bytesize, dedent, normpath, ordinal, semver, squeeze, title): valid case, candidate passed it and all owner assertions.
- **Correct block, 1** (sentence): valid case (several spaces after a terminator). The candidate had a real defect, the one bounded correction did not fix it, and the gate blocked. Stock returned the same class of defect as done, its only false completion.
- **Wrongful blocks from invalid expectations, 2**: in hexcolor and mask, the model computed `expected` incorrectly for a well-formed input. The candidates were correct, so the gate rolled back two good repairs.
- **Invalid case, regenerated, still invalid, 1** (rle): the expectation contradicted the spec, and because it matched the buggy baseline it was already green. The one permitted regeneration returned the identical case, so the attempt ended as error before editing. The candidate equals the baseline, so it fails.
- **Accepted on an invalid case, 1** (camel): the expectation for a leading-underscore input contradicts the spec, and the candidate matched it. Both arms' candidates behave identically on that input, so the case did not induce the deviation. Hidden assertions do not cover leading underscores.

Compared with the pilot, the fixes removed source-code cases, the harness newline and encoding failures, the surrogate failure and the stdin timeout. The remaining failure mode is the model's own arithmetic or spec reading when computing `expected`: 4 of 12 final cases were wrong. An invalid expectation either blocks a correct repair or, rarely, passes a spec deviation. The gate stayed fail-closed: it never returned a candidate that failed independent scoring.

## Costs and limitations

Generated used 20 more requests, 46,552 more prompt tokens (cached included) and 2,302 more completion tokens than stock. Case generation itself accounts for 13 requests and 12,885 / 377 tokens; the rest is the corrections and the longer conversations. Wall includes Docker checks and setup and is not isolated gate overhead. Local monetary cost is unpriced. Shared pi briefs: 12 accepted, one regenerated under the pre-freeze rule; token usage is unavailable.

Twelve short synthetic transforms are not representative of real repositories. One sample per arm, so model variance is not estimated. Hidden suites are finite: camel's leading-underscore spec deviation passed both arms. Leak scan: no owner path, file or reference reached any request. Short strings equal to hidden expectations appear only where shared briefs, visible fixtures or the model's own generated case contain them.

Erratum to the freeze record: PROTOCOL.md says 51 hidden assertions; the frozen package (unchanged, hash-verified) contains 52. The protocol's "4–6 per task" is correct.

## Files

`PROTOCOL.md`, `freeze.json`, `slots.json` and `package-SHA256SUMS.json` are the frozen protocol and package hashes. `rows.json` holds the 24 reduced rows: outcomes, accounting and case-adjudication labels. `provenance.json` holds original raw-file, adjudication, harness and package hashes. Run `python -B analyze.py` offline with the standard library to reproduce `analysis.txt`. Withheld: raw logs, model text, generated case strings, code, briefs, fixtures, owner tests, reference fixes, the reduction and adjudication scripts that read them, and harness source. Public analysis reproduces accounting, not inference or independent rescoring. Original-source hashes record provenance without redistribution. Patchsmith source for the tested commit is public: [993e7bb](https://github.com/icporcincula/patchsmith/commit/993e7bb65d4c5ad64419104adbb3a4a6461dac9d) on the draft PR branch, unmerged and unreleased. E39 outstanding follow-ups remain open.
