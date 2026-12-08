# pi harness studies: results

Prepared 2026-12-08. Four scored runs, all one repeat each: 32 tasks, 32 tasks, then the same 16 fresh tasks twice. Qwen4-35B-A3B on Basalt v0.7.0 throughout. Intervals are task-clustered paired bootstrap (10,000 resamples). Success is graded by hidden tests; a protected-file change counts as failure.

## Brief-writing slot: pi vs opencode (32 tasks)

Both harnesses wrote a fresh brief; the same Qwen4 implementer (Patchsmith v5, 30 turns) then used it. No review round.

| Measure | pi | opencode | pi vs opencode, 95% interval |
|---|---|---|---|
| Tasks solved | 26/32 | 23/32 | +0.094 (-0.031 to +0.219) |
| Discordant tasks | pi only 4 | opencode only 1 | |
| Median total tokens (server log) | 45,719 | 245,124 | ratio 0.19 (0.12-0.27) |
| Median wall-clock | 24.5 s | 65.7 s | 0.37 (0.29-0.51) |
| Median tool calls | 9.5 | 26 | 0.37 (0.22-0.59) |

Frozen rule: pi non-inferior (lower bound above -0.15) and lighter (tokens and wall-clock both at least 25% lower): both hold. Two pi attempts failed on the server's RAM guard and were archived (`rows-infra-failed.jsonl`) and rerun once with the user's approval; the plan had no rerun rule, so this is a disclosed deviation.

## Implementer slot: pi vs Patchsmith v5 (32 tasks, same frozen briefs)

| Measure | pi | Patchsmith v5 | pi vs Patchsmith, 95% interval |
|---|---|---|---|
| Tasks solved | 26/32 | 26/32 | 0.000 (0.000 to 0.000) |
| Median total tokens | 43,009 | 18,561 | ratio 2.32 (1.88-2.71) |
| Median wall-clock | 22.9 s | 8.9 s | 2.58 (2.16-3.15) |
| Median requests | 8 | 4 | 2.0 (1.75-2.5) |

The same six tasks failed in both arms (no discordant pair), so the zero interval reflects no separation, not a precise estimate. pi is not lighter here; Patchsmith v5 stays the implementer.

## Brief-writing slot on 16 fresh tasks, run twice

16 tasks authored the same day (8 bug fixes, 8 small features, Python and JavaScript), validated offline, never run by a model before. Second run: same tasks, reversed order, fresh briefs.

| Run | pi solved | opencode solved | pi - opencode (95% interval) | Median tokens, pi / opencode | Median wall-clock, pi / opencode | Frozen switch rule |
|---|---|---|---|---|---|---|
| Fresh run 1 | 13/16 | 16/16 | -0.188 (-0.375 to 0.000) | 45,285 / 188,252 | 21.8 s / 51.4 s | not met (not non-inferior) |
| Fresh run 2 | 16/16 | 15/16 | +0.062 (0.000 to +0.188) | 61,501 / 183,450 | 21.5 s / 43.3 s | met |

The two runs disagree on quality in opposite directions, by about 0.25 between them. Pooled counts are descriptive only (the frozen analyses are per run): 29/32 vs 31/32 on the fresh tasks; 55/64 vs 54/64 with the first study.

pi's three failures in fresh run 1 were inspected afterwards (descriptive, not a test): in each, the pi brief carried a wrong detail the implementer followed (a rule placed at the wrong pipeline stage, a dropped condition, an invented helper), while opencode's brief for the same task did not. The pi briefs for those tasks used more tool calls than pi's median, so fewer tool calls do not explain them. Brief texts are not released.

## Conclusion

- pi is the faster brief writer in all three comparisons (about a fifth to a third of opencode's tokens, 0.37 to 0.50 of its wall-clock).
- No stable quality difference: the three brief-slot comparisons gave +0.094, -0.188 and +0.062 for pi minus opencode, with intervals that include zero or touch it.
- As the implementer, pi tied Patchsmith v5 on success and was about 2.6x slower with 2.3x the tokens.
- The local coding baseline is therefore: pi writes the brief, Patchsmith v5 implements (Qwen4 on Basalt). This is a workflow choice for speed, not a ranking of the harnesses.

## Limits

One repeat per run, 16 to 32 tasks per run, one model, one machine; ceiling effects (most tasks solved); the fresh tasks are simpler than the first pool (three-stage, no migrations or refactors). The sampler each harness sends was not observable and was not forced equal. Token counts come from the server log, not each harness's own accounting. A harness-specific prompt was not tested. The fresh run 1 plan's file hash for the wrapper driver predates a later edit that added the repeat option; the scored run itself was unaffected. Nothing here is an independent replication.
