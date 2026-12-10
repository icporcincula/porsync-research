# Results: speculative decoding on or off for coding-agent work

One run, 2026-12-10. Qwen4-35B-A3B NVFP4 on Basalt v0.7.0 (port 8096, INT8 KV, 128K context, effort low, one request at a time, server restarted every 4 tasks, at least 12 GB free RAM at launch) as the implementer under Patchsmith v5 (30 turns, 30,000 budget). 72 tasks (the pool used in the larger-pool brief study), 2 repeats with a new task order each, arm order balanced per server session (order seed 7401, arm seed 7403), 288 attempts in 72 server sessions. The briefs are the frozen pi briefs written once under default drafting in that earlier study and reused for both arms, so the comparison covers the implementation step only. The plan and analysis rule were frozen before the first scored attempt ([plan.json](plan.json)).

- **S:** default drafting (MTP, window 8).
- **Z:** `--spec 0` (plain decoding).

## Result

| Measure | S | Z | S/Z (95% interval) |
|---|---|---|---|
| Verified passes | 72 / 144 | 72 / 144 | |
| Task seconds (sum) | 1,253 | 1,618 | |
| Startup and stop seconds (sum) | 1,525 | 1,435 | |
| Passes per hour, task time only | 206.9 | 160.2 | **1.29 (1.17 to 1.42)** |
| Passes per hour, including startup | 93.3 | 84.9 | **1.10 (1.03 to 1.18)** |
| Median seconds per attempt | 8.5 | 10.9 | |
| Success difference S minus Z | | | **0.000 (-0.028 to +0.028)** |

Paired task-clustered percentile bootstrap, 10,000 resamples, seed 7402; the unit is a task. Startup time is shared out in proportion to attempts.

**Claim rule (frozen):** a speed claim only if the ratio's lower bound exceeds 1.0 and success is non-inferior (lower bound of S minus Z at least -0.10). Both hold, so drafting is supported as non-inferior on success and faster on this workload: about 29% more verified passes per task-hour and about 10% more per operational hour.

## Reading it

- The gain is far below the roughly 4x decode-speed gain seen in an unscored engine pilot (token-weighted decode, conv/struct/prose fixtures). These agent tasks are short (median 8.5 s versus 10.9 s), and prompt processing, tool calls and restarts take much of the time. Startup and stop cost, about 1,500 s per arm, exceeded task time in both arms, which is why the startup-inclusive ratio is smaller. A workload with longer generations per restart would see more.
- The pass rate was about 50% on this hard pool, so the success comparison has limited room to show a difference in either direction. The interval is nevertheless within about 3 points either way.
- Basalt's counters showed decode of about 170 to 180 tokens per second in arm S sessions and about 96 to 103 in arm Z sessions (descriptive; not an analysis input).

## Disclosures

- No stop, void, rerun, server error or out-of-memory event occurred, and no traceback. Mid-run, free RAM briefly fell to about 2.2 GB (guard 2 GiB) while a browser was open; the browser was closed and no attempt was voided. Timing in the sessions around that moment may carry a little noise.
- The frozen plan has two label slips, left as frozen: its `pool` field reads "t66h scored (32)" (a leftover string; the pool used is the 72 tasks in `order`), and its `pi` field records version 1.9.0, the global pi at run time. The reused briefs were written by pi 0.73.1; pi did not run in this study.
- The harness samples without a seed and Basalt does not log the sampler each harness sends, so per-attempt outcomes can differ between runs. The paired design absorbs this.
- An unscored engine pilot and a short dry run preceded the freeze; neither is part of these data and neither is released.

## Limits

One engine, one model, one drafter, one pack. Briefs were written once under drafting and reused, so the study measures the implementation step, not the brief writer. 72 tasks, 2 repeats, one task author. Not a claim about other drafters, engines or longer-generation workloads. Task text, hidden tests, briefs, patches and transcripts stay private.
