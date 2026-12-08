# E68 Phase 2 and Phase 3 results — 2026-12-08

Selected evidence preparation of the completed run. One repeat, 32 tasks; descriptive limits. Publication is handled separately. Historical source status described the private draft before this preparation.

## Design
- Pool: the 32 scored `t66h-*` tasks, order seed 6604, hidden-test scoring, protected-file violation counts as failure. One repeat.
- Harness: Patchsmith v5 (30 turns, 30,000 context budget, E52 client wrapper). Orchestrator/reviewer: Qwen4-35B-A3B NVFP4 on Basalt v0.7.0 inside opencode (reasoning effort low by server default).
- Phase 2 (implementer Bonsai 2.5): A task text only; C fixed template brief; B Basalt-written brief + Basalt review + one REVISE round.
- Phase 3 (implementer Qwen4 on Basalt, sampler 0.6/0.95/20): D0 task text only; D the frozen Phase 2 brief for that task. No review round.
- Frozen plans: `phase2/plan.json` and `phase3/plan.json`. Analysis `scripts/e68_analyze.py`: task-clustered paired bootstrap, 10,000 resamples (seed 6606 Phase 2, 6607 Phase 3); lift only if the point difference is at least +0.15 and the lower 95% bound is above 0.

## Results (successes of 32)
| Arm | Passed | Failure codes |
|---|---|---|
| A Bonsai alone | 19 | wrong_patch 11, server_error 1, truncation 1 |
| C Bonsai + template | 15 | wrong_patch 13, truncation 2, server_error 2 |
| B1 Bonsai + Basalt brief | 25 | wrong_patch 7 |
| B final (after review) | 25 | Basalt passed all 32 B1 results, so no REVISE round ran |
| D0 Qwen4 alone | 14 | wrong_patch 18 |
| D Qwen4 + Basalt brief | 26 | wrong_patch 6 |

| Comparison | Difference | 95% interval | Verdict |
|---|---|---|---|
| B − A | +0.19 | 0.03 to 0.34 | lift |
| B − C | +0.31 | 0.13 to 0.50 | lift |
| C − A | −0.13 | −0.28 to 0.00 | inconclusive |
| D − D0 (brief effect) | +0.38 | 0.22 to 0.56 | lift |
| D − A | +0.22 | 0.09 to 0.38 | lift |
| D − B1 (implementer swap, same brief) | +0.03 | 0.00 to 0.09 | inconclusive |
| D0 − A (model gap) | −0.16 | −0.28 to −0.03 | inconclusive under the frozen rule (interval below zero) |

## Speed (descriptive, one run each)
- Basalt (Qwen4) in the Phase 2 orchestration: decode 175 to 182 tok/s, prefill 4,900 to 6,200 tok/s.
- Basalt as implementer: decode about 195 to 215 tok/s per server session, about 138 tok/s mean per request; mean task time D0 12.4 s, D 8.5 s.
- Bonsai: about 51 tok/s on A and C, 43.5 on B1; mean task time A 106 s, C 134 s, B1 38 s.

## Reading
A brief written by Qwen4 raised pass rates for both implementers; the fixed template brief did not (and may have hurt). Bonsai added nothing measurable over Qwen4 once the brief existed (D 26/32 versus B1 25/32; inconclusive, not proof of equivalence). Qwen4 alone was probably worse than Bonsai alone.

## Limits
- One repeat, 32 tasks, ceiling effect; intervals are wide.
- Briefs and the Phase 3 implementer come from the same model; Qwen4 used a different sampler from Bonsai; Qwen4 effort low by server default (per-request value not confirmed).
- Phase 2 and Phase 3 ran in different sessions; cross-phase comparisons (D0−A, D−A, D−B1) are descriptive.
- E52 client wrapper, not the E66 Patchsmith client. Review sees visible tests only. The REVISE path never ran (all PASS).
- Server errors in A (1) and C (2) are kept as recorded rows; none triggered a stop.
- Hidden-test failures are mostly `wrong_patch`; no analysis of why was run.

