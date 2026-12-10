# Results: how much harness input budget does the Qwen4 implementer need

One run, 2026-12-10 to 2026-12-11. Qwen4-35B-A3B NVFP4 on Basalt v0.7.0 (port 8096, INT8 KV, 128K server context for every arm, effort low, one request at a time, server restarted every 4 tasks, at least 12 GB free RAM at launch) as the implementer under Patchsmith v5 (30 turns). The only thing varied was Patchsmith's input budget (`PS_CTX_BUDGET`): 8,000, 16,000, 30,000 (today's baseline) and 60,000 tokens. 72 tasks (the pool used in the larger-pool brief study), 2 repeats with a new task order each, 576 attempts in 144 server sessions (one per chunk and arm; order seed 7601, arm seed 7603, arm order a cyclic shift of one seeded order). The briefs are the frozen pi briefs from that earlier study, reused for every arm, so the comparison covers the implementation step only. The plan and analysis rule were frozen before the first scored attempt ([plan.json](plan.json)).

## Result

| Arm (budget) | Verified passes | Pass rate | Difference vs B30 (95% interval) | Median seconds | Median turns | Median peak prompt (tokens) | Attempts with compaction | Budget stops |
|---|---|---|---|---|---|---|---|---|
| B8 (8,000) | 73 / 144 | 0.507 | +0.021 (0.000 to +0.049) | 8.5 | 4 | 4,937 | 70 (mean 0.76 per attempt) | 0 |
| B16 (16,000) | 72 / 144 | 0.500 | +0.014 (-0.014 to +0.042) | 8.4 | 4 | 5,089 | 0 | 0 |
| B30 (30,000) | 70 / 144 | 0.486 | baseline | 8.5 | 4 | 5,094 | 0 | 0 |
| B60 (60,000) | 72 / 144 | 0.500 | +0.014 (0.000 to +0.035) | 8.4 | 4 | 5,071 | 0 | 0 |

Paired task-clustered percentile bootstrap, 10,000 resamples, seed 7602; the unit is a task, so all four arms are compared on the same tasks.

**Claim rule (frozen):** a smaller budget is recommended only if its lower bound against B30 is at least -0.10 and it saves time per attempt; B60 is tested for superiority (lower bound above 0). Outcome:
- **B8 and B16 are non-inferior** to B30 on success (lower bounds 0.000 and -0.014, well above -0.10).
- **No practical time saving.** Median seconds per attempt are 8.5 (B8), 8.4 (B16), 8.5 (B30) and 8.4 (B60). The 0.1 s for B16 is below the resolution of the timing and is not treated as a saving; B8 is level with B30. A strict reading of "lower median" would count B16, so this is disclosed as a judgement. Summed task seconds (B8 1,235; B16 1,522; B30 1,258; B60 1,939) are driven by single slow attempts, including one 720 s timeout in B60, and are not used.
- **B60 is not shown superior**: its lower bound is 0.000, not above 0.
- So the label is non-inferior with no time saving, and no change to the 30,000 default is recommended on this evidence. All four arms are level.

## Reading it

- **The budget rarely binds on these tasks.** Median peak prompt is about 5,000 tokens in every arm (90th percentile 5.3K to 5.5K; largest 5,657 in B8 and 7,638 in B60). The starting context (preload plus task) is about 2,890 tokens at the median in every arm.
- **B16, B30 and B60 are the same program in practice.** Compaction starts at 60% of the budget, 9,600 tokens for B16, above the largest prompt seen in that arm (6,770). Nothing was ever stubbed or stopped in those three arms, so their differences (0.486 to 0.500) are run-to-run noise on identical behavior. That spread is a measure of the noise around the B8 comparison.
- **B8 is the only arm that did anything.** Stubbing of old tool output began once a prompt passed 4,800 tokens, which happened in 70 of 144 attempts (up to 8 times in one attempt). Success did not fall (73/144 versus 70/144). Within B8, attempts that compacted passed 42/70 and those that did not 31/74; this is descriptive only, since compaction happens in longer attempts and the groups are not comparable.
- **Hard stops never occurred.** No attempt ended as `context_budget` at any budget, so a budget below 8,000 was not tested and the effect of a budget tight enough to stop attempts is unmeasured.
- The pass rate was about 50% on this hard pool and tasks are short (median 4 turns, 8.5 s), so the result is about short repair tasks. Long multi-file tasks may use much more context.

## Disclosures

- No server error, out-of-memory event, setup error, void or rerun occurred. One attempt (B60, about 720 s) hit the wall-clock limit and counts as a failure (`execution_error`). 16 of 576 rows carry `brief_valid` false from the reused brief records; they are kept and counted. Free RAM fell to about 2.4 GiB at its lowest (guard 2 GiB) with no voided attempt.
- The frozen plan has two label slips, left as frozen: its `pool` field reads "t66h scored (32)" (a leftover string; the pool used is the 72 tasks in `order`), and its `pi` field records version 1.9.0, the global pi at run time. The reused briefs were written by pi 0.73.1; pi did not run in this study.
- Before the freeze, Patchsmith's loop was given two log lines so the study could count compaction and measure the starting context: a `compact` event when old tool output is stubbed and an `initial_context_est` field on the start event. Control flow is unchanged. This file lives in a separate private repository and is not hashed in the plan. An unscored two-task plumbing check at B8 and B60 ran twice (before and after that change); neither is part of these data and neither is released.
- The harness samples without a seed and Basalt does not log the sampler each harness sends, so per-attempt outcomes can differ between runs. The paired design absorbs this.
- The result is a harness-side budget only. The server stayed at 131,072 tokens in every arm; whether a smaller server context frees VRAM or time is a separate deployment comparison and was not measured.

## Limits

One engine, one model, one pack, one harness. Briefs written once and reused. 72 tasks, 2 repeats, one task author. Not a claim about other harnesses, longer tasks, budgets below 8,000 tokens, retrieval or oracle-evidence arms, or a smaller server context. Task text, hidden tests, briefs, patches and transcripts stay private.
