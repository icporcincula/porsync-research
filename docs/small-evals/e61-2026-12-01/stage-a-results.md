# E61 stage A: reasoning budget in the full local loop (development results, private)

Run 2026-11-30 22:42 to 2026-12-01 03:21 on the shared RTX 5060 Ti, unattended, local models only. Protocol: [draft](e61-stall-budget-fullloop-protocol-draft.md) and [amendment 1](e61-amendment-1.md) (decisions, deviations and harness interruptions, all set or recorded before the affected data). **Development study on the 11 e45-v2 local-arm new-script/scorer tasks the stall was diagnosed on. Not held-out, not pooled with the sealed cohort, no confirmation claim.** No frontier call, no paid API, no publication, no push, no router change.

**Analyzer decision: `promising` (development only).** Stage B (fresh tasks) was not run and needs authorization.

## What was run

- Arm C: stock `stock server script`. Arm B: same server plus `--reasoning-budget 2048` (`budget server script`). Same pinned llama.cpp b50/`8d60873` and Inkling 2 Mini IQ3 model; the runner checked the live command line per arm.
- Unchanged Patchsmith v5 loop at the e45-v2 settings (temperature 0, 30k context, 8192 per-turn output, 30 turns, 20 min cap), local only: an escalation trigger ended the attempt and was recorded, not escalated. Verdict by `auto-verdict-v1` on the first result, labelled "auto-accepted (test-verified)".
- 11 tasks x 2 arms x 2 repeats = 44 attempts, block order C r1, B r1, B r2, C r2. All 44 have a row. A pass-through proxy recorded each turn (byte pass-through unit-tested).

## Results (OBSERVED)

| | C (stock) | B (budget 2048) |
|---|---|---|
| Stall (blocked/no tool calls or 2+ empty turns), attempts | 9 of 22 (41%) | 1 of 22 (5%) |
| Auto-accepted, attempts | 14 of 22 (64%) | 19 of 22 (86%) |
| Turns ending `finish_reason: length` (proxy) | 39 of 130 | 5 of 145 |
| Reasoning characters per turn (proxy, mean) | about 7,990 | about 4,050 |

Per-task paired stall difference (B minus C, mean over repeats): -0.36, 95% task-bootstrap interval -0.64 to -0.14 (10,000 resamples, seed 6161). Reading rule: C baseline 41% (above 15%), B stall at most half of C, interval below 0, B acceptance not under C: `promising`.

Per task and repeat (a = accepted, S = stall, e = HTTP error rows noted below):

| task | C r1 | C r2 | B r1 | B r2 |
|---|---|---|---|---|
| v2b-dedupe-lines | a | a | a | a |
| v2c-csv-sum | a | a | rej (e) | a |
| v2e-wordfreq | a | a | a | a |
| v3h-markans | a | a | a | a |
| v4h-pivot | a | rej (e) | a | a |
| v5g-rank | rej S | a | a | a |
| v6g-ranges | a | a | a | a |
| v7h-passk | rej S | rej S | a | a |
| v8g-spiral | rej S (e) | a, S | rej (e) | a |
| v9f-mdtable | rej S | a, S | a | a |
| v9g-flaky | rej S | rej S | rej S | a |

- The three tasks that stalled in both original-cohort replays and E53 (v7h-passk, v9g-flaky, v9f-mdtable) stalled in 6 of 6 C attempts and 1 of 6 B attempts (B r1 v9g-flaky hit the 20 min cap).
- Four attempts ended in an HTTP 500 from the server (two C, two B: C r1 v8g, C r2 v4h, B r1 v2c, B r1 v8g). The pattern matches the earlier finding that the server rejects malformed tool-call JSON; counted as local failures, as in E45. The two C cases are not in the stall count unless they had 2+ empty turns (C r1 v8g did).
- Original e45-v2 local first-pass on these 11 tasks was 6 of 11 accepted, 5 stalled or errored: C reproduced it (stall 41% vs 45%).

## Cautions (do not overread)

- 11 tasks, seen before, one model, one budget value, one build. Task-clustered; the 4 attempts per task are not independent.
- Repeats were planned as deterministic duplicates (temperature 0). In the full loop they were not: turns differed in most pairs, and verdict flips occurred in 7 of 22 task/arm pairs. So run-to-run variation exists inside both arms and the noise floor is about as large as some per-task differences.
- Block order confounds time and warm state with arm (C first, B second, B, C). The C r2 block ran last and still stalled at similar rates, which argues against a simple order effect, but order was not randomized.
- The budget is per thinking section, so the proxy's lower reasoning size is partly the mechanism, not independent evidence of task quality. Acceptance is test-verified, not a quality or safety result; wall time per attempt was not the endpoint (B stall attempts still took up to 1,200 s).
- No spot-audit diffs were read; I do not judge them. Accepted B diffs are saved under `the private run directory/raw/*.patch.diff` if you want to read any.

## Harness events (all disclosed in the amendment)

Three launches failed before any request (a pipe held open by the server child; a task-directory name mismatch; pinned-file check after an amendment edit). One attempt (B r1 v9f-mdtable) was cut off at 00:42 by my background tool's time limit, not by the model or server; its partial evidence is kept under `the private run directory/interrupted/` and it was rerun once from a fresh workspace and scored. No other attempt was retried or replaced.

## Integrity

e45 v1 log `2d40ccd3...` and cohort seal `157b16a2...` unchanged; the frozen script pins still match (`e61_run.py check` ok); no e45 file or `.attempt` marker written; server stopped, GPU idle. Raw rows, proxy log, transcripts and diffs are in git-ignored `the private run directory/`.

## What this licenses

Stage A says `promising`, so a stage B on fresh, verified tasks (at least 16 new-script/scorer plus 8 single/multi-file controls, authored and checked before any request) is justified. That needs authorization and authoring time. Not licensed: any default or router change, any claim about the sealed cohort, or publication; the public evidence rule (CLAUDE.md) applies if you later authorize publishing E61.
