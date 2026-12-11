# E66 Stage B results: Microsoft FreeHand versus Patchsmith v5 on two local models

Prepared 2026-12-11. One run, 32 tasks x 2 repeats x 2 harnesses x 2 models = 256 attempts, all recorded. Descriptive limits; no claim beyond this pool.

## Result

| Model | FreeHand | Patchsmith v5 | FreeHand minus v5 | 95% interval | Throughput ratio (lower bound) | Label |
| --- | ---: | ---: | ---: | --- | ---: | --- |
| Inkling 2 Mini UD-IQ3_XXS | 45 / 64 | 35 / 64 | +0.156 | 0.000 to +0.313 | 0.70 (0.49) | inconclusive |
| Ternary Bonsai 2.5 27B PTQ1_0 | 46 / 64 | 13 / 64 | +0.516 | +0.344 to +0.672 | 0.19 (0.11) | inconclusive |

The difference is the mean over tasks of FreeHand success minus Patchsmith v5 success, with a task-clustered percentile bootstrap (10,000 resamples, seed 6602) and the frozen margin of -0.10. Both lower bounds are above the margin, so **FreeHand is non-inferior to Patchsmith v5 on success for both models** and numerically ahead: clearly on Bonsai, and on Inkling by a margin whose interval touches zero. The throughput ratio is FreeHand successes per wall second divided by Patchsmith v5 successes per wall second. The frozen rule for an efficiency claim needs a ratio of at least 1.15 with a lower bound above 1.0; FreeHand is slower per success (0.70 and 0.19), so the label is `inconclusive` for both models and **no efficiency claim is made for FreeHand**.

## Descriptive detail

| Model / harness | Passes | Median wall (s) | Total wall (s) | Cap-time attempts | Median completion tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| Inkling / FreeHand | 45 / 64 | 404.9 | 31,747 | 7 | 18,284 |
| Inkling / Patchsmith v5 | 35 / 64 | 161.1 | 17,259 | 0 | 7,461 |
| Bonsai / FreeHand | 46 / 64 | 389.4 | 32,365 | 7 | 19,759 |
| Bonsai / Patchsmith v5 | 13 / 64 | 19.8 | 1,696 | 0 | 579 |

- By task (pooling the two repeats), FreeHand passed more than v5 on 10 of 32 tasks on Inkling and 21 of 32 on Bonsai; v5 passed more on 3 and 1 tasks.
- By family, FreeHand passed more attempts than v5 in every family on both models (for example Bonsai refactor 13 / 16 against 0 / 16, Inkling refactor 8 / 16 against 4 / 16). Families are 16 attempts per cell, so these splits are descriptive only.
- Bonsai under Patchsmith v5 mostly stopped early (the `max_turns` stop or a loop stop), which explains its low success count and its median wall time of about 20 s. This is observed behaviour, not removed or retried.
- FreeHand reached the 1,200 s attempt cap in 7 of 64 attempts on each model; v5 never did. Capped attempts are still scored by the hidden tests on the work saved at the cap: 3 of the 14 passed, 11 failed. No attempt hit the 65,536 generated-token cap.
- Four FreeHand rows carry a `server_error` flag (three Inkling, one Bonsai); they are valid scored attempts and are kept.

## What this does and does not show

- It compares two complete harness-and-client setups on two quantised local models and one fixed 32-task pool, two repeats each. Differences include the harness, the prompt format, the tool set and Patchsmith's own client (temperature 0, thinking off; see the freeze record), not the harness logic alone.
- Inkling and Bonsai ran with different server settings (q8 KV and ubatch 256 for Inkling, defaults for Bonsai); results are reported per model and the model-by-harness interaction is exploratory.
- The 128 base-harness Patchsmith rows from the earlier, misconfigured run are a separate historical record and are not part of this analysis.
- The interval for Inkling touches zero. The Bonsai gap is large, but it is dominated by one harness stopping early on one model; it should not be read as a general ranking.
- A deleted model file and a failed first start delayed the v5 arm; no scored attempt was lost or rerun (see the freeze record).
- Small pool, two repeats, no human audit of the saved success labels. E39's unresolved follow-ups remain open.
