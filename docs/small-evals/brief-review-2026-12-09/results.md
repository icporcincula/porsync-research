# Brief quality and REVISE path: results

Run 2026-12-08 to 2026-12-09. Unnumbered private study on the local coding baseline (Qwen4-35B-A3B NVFP4 on Basalt v0.7.0, Patchsmith v5 implementer), following the [pi harness studies](../pi-harness-2026-12-08/README.md). Frozen configuration: [plan.json](plan.json). Saved analysis: [analysis.json](analysis.json), recomputed offline by `scripts/analyze.py`.

## Design

48 fresh tasks never run by any model (24 py, 24 js: 16 bug fixes, 16 harder stateful bug fixes, 16 small features), 3 repeats, fresh briefs each repeat, per-task arm order shuffled. Arms: N no brief; P a pi 0.73.1 brief; O an opencode brief; PR the same pi brief after a Qwen4 review that sees the ticket, the brief and the repository with its visible tests (no hidden tests), with one pi rewrite and a new implementation attempt on REVISE (PR reuses P's attempt when the review passes). Success is the sealed hidden suite plus the protected-file and forbidden-pattern checks, as in the E66/E68 studies. Task unit is the success rate over the 3 repeats; paired task-clustered percentile bootstrap, 10,000 resamples, seed 7202. Decision rules frozen before the run: P minus O non-inferior if the lower 95% bound is at least -0.10, `pi_worse` if the upper bound is below 0; brief effect claimed only if the P-N and O-N lower bounds exceed 0; reviewer lift only if PR minus P is at least +0.05 with a lower bound above 0, harm if the upper bound is below 0.

## Result

463 attempt rows (144 each for N, O, P plus 31 PR re-implementations), 144 reviews, 319 brief steps, all briefs valid.

| Contrast (48 tasks) | Difference | 95% interval | Label |
|---|---|---|---|
| P minus O | -0.069 | -0.139 to -0.007 | `pi_worse` |
| P minus N | +0.257 | +0.139 to +0.382 | brief effect holds |
| O minus N | +0.326 | +0.201 to +0.451 | brief effect holds |
| PR minus P | +0.028 | -0.007 to +0.069 | `inconclusive` |

Successes of 144 attempts: N 76, P 113, O 123. P minus O reaches zero at the upper bound by 0.007, so it is a marginal result. The gap sits in the 32 easier tasks (O 80/96, P 70/96); on the 16 harder stateful tasks both scored 43/48.

Weight, medians per brief step (pi against opencode): 35,676 against 237,731 total tokens (ratio 0.15), 8,592 against 33,668 uncached tokens (0.255), 20.1 against 53.8 s (0.37), 7 against 25.5 tool calls, 7 against 13 requests.

Reviewer: 31 of 144 reviews returned REVISE (21.5%). Of the 31 pi briefs that failed, 11 were flagged (recall 0.355); of the 31 flags, 11 were on briefs that failed (precision 0.355) and 20 on briefs that worked. Of the 31 rewrites, 24 solved the task: 5 fixed a failed P attempt and 1 broke a working one. A median review took 52.8 s and about 134,000 tokens.

## Failed pi briefs, descriptive

One reader classified all 31 failed pi attempts with a rubric fixed beforehand, from the ticket, the final diff and the saved hidden-test failure; the brief text was read for 10 of them. Counts are of what the final patch got wrong, not of who got it wrong: wrong formula 13, wrong placement (a rule applied in the wrong stage or output) 9, dropped condition 6, other 3, missing file 0. Four tasks failed in all three repeats and account for 16 of the 31. Ticket text and briefs are withheld, so these counts cannot be independently checked.

## Limits and deviations

One model, one machine, one task author; the tasks share a preview, rehearsal and card structure so errors may cluster; pi reached the ceiling on the 8 dev tasks used for an unscored calibration, and the 16 harder tasks were not calibrated; the sampler each harness sends is not observable; the reviewer sees only visible tests; PR reuses P's attempt on PASS by construction; the taxonomy is one reader. The run was interrupted by the tooling and by Basalt's RAM guard, handled by three amendments written before the affected steps were rerun: A1 (one interrupted review rerun), A2 (one interrupted brief rerun), A3 (two infrastructure-failed rows and one brief voided and the task re-run once; the voided rows are in [rows-voided-A3.jsonl](rows-voided-A3.jsonl)). Nothing else was rerun.
