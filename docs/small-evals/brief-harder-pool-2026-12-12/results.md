# Results: pi brief versus no brief on two harder pools (t74x and t75x)

Prepared 2026-12-12. Two unnumbered private development evals. Descriptive analysis only; no claim rule was set for either. Source: `rows-t74x.jsonl`, `rows-t75x.jsonl` (reduced), frozen plans `plan-t74x.json` and `plan-t75x.json`, saved `analysis.json`, offline `scripts/analyze.py`.

Both runs: Qwen4-35B-A3B NVFP4 on Basalt v0.7.0 as the implementer under Patchsmith v5 (30 turns, 30,000-token input budget), 60 scored tasks x 3 repeats x 2 arms = 360 attempts per pool. Arm N has no brief. Arm P has a `BRIEF.md` written per attempt by pi 1.9.0 (the version frozen in each plan) running the same local Qwen4. A fresh Basalt server per chunk of four tasks and a fresh session per task. Success is the sealed hidden tests passing with no protected-file change. The task unit is the pass rate over three repeats; the interval is a task-clustered paired percentile bootstrap, 10,000 resamples, seed 7302, of P minus N.

## Pool t74x (60 tasks: 18 easy-moderate, 24 moderate, 18 hard), authored by astra (a GPT model)

| | N | P | P minus N | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Overall | 113/180 (63%) | 129/180 (72%) | +0.089 | -0.006 to +0.183 |
| Easy-moderate | 42/54 | 43/54 | +0.019 | -0.130 to +0.167 |
| Moderate | 39/72 | 48/72 | +0.125 | -0.042 to +0.278 |
| Hard | 32/54 | 38/54 | +0.111 | -0.056 to +0.278 |

Per task: P ahead on 23, N ahead on 11, tied on 26 (14 solved 3/3 in both arms, 1 solved none). Outcomes: 63 wrong patches and 4 loops without a brief; 51 wrong patches with one. Median task seconds as recorded: N 13.7, P 7.3. The pool was easier than intended (target 10 to 40% without a brief; observed 63%).

## Pool t75x (60 tasks: 18 mid, 42 hard), authored by astra (a GPT model), a new pool built to be harder

| | N | P | P minus N | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Overall | 60/180 (33%) | 86/180 (48%) | +0.144 | +0.061 to +0.228 |
| Mid | 31/54 | 35/54 | +0.074 | -0.093 to +0.241 |
| Hard | 29/126 | 51/126 | +0.175 | +0.079 to +0.278 |

Per task: P ahead on 27, N ahead on 8, tied on 25 (12 solved none in either arm, 3 solved all in both). Outcomes: 114 wrong patches, 4 loops and 2 boundary violations without a brief; 94 wrong patches with one. Median task seconds as recorded: N 15.4, P 8.2. The target was 15 to 40% without a brief and 35 to 65% with one; observed 33% and 48%.

The recorded task seconds are the implementer's harness time. They may not include the brief-writing step, so they are not a net speed comparison.

## Calibration and deviations

- An unscored calibration on 20 separate `dev75x` tasks (one repeat) came before the t75x run: N 7/20, P 10/20. A 10-task `dev74x` calibration before t74x read N 5/10, P 6/10. Neither was used to change any task, and those rows are not released.
- t74x: the first run stopped at its background time limit and left `r3-P-t74x-warehouse-hold-release` started without a row. Under the no-rerun rule that is an infrastructure stop. The marker and stale workspace were cleared and the attempt was run once, then the run resumed. Two earlier resume attempts stopped on the no-rerun rule and on a Windows read-only file in a stale workspace, and produced no rows. No other attempt was rerun and no recorded row changed.
- t75x: no interruption and no rerun. All 360 rows recorded. No server errors or out-of-memory stops in either run.
- Both plans are run plans, not frozen study registrations: no study ID, no claim rule, no non-inferiority or superiority threshold.
- The sampler each harness sends to the server is not logged by Basalt (disclosed in both plans).

## Readings that are supported, and ones that are not

The brief lift was +0.089 on the easier pool (interval includes zero) and +0.144 on the harder pool (interval excludes zero). The two intervals overlap. The data are consistent with a larger brief effect when the no-brief rate is lower, but this is one comparison across two pools by the same author, with different tasks and no pre-set rule, so it does not establish that the effect depends on difficulty. The mid tier on t75x shows no lift distinguishable from zero. Twelve t75x tasks failed in every attempt in both arms.
