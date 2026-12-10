# Results: brief writer on a larger, mixed-difficulty pool

One run, 2026-12-09 to 2026-12-10. Qwen4-35B-A3B NVFP4 on Basalt v0.7.0 (port 8096, INT8 KV, 128K context, effort low, drafting on, one request at a time, server restarted every 4 tasks) as the implementer under Patchsmith v5 (30 turns, 30,000 budget). The brief writer is pi 0.73.1 (arm P) or opencode (arm O); arm N has no brief. 72 fresh tasks (24 bounded bug fixes, 24 stateful bug fixes, 24 small features; 36 Python, 36 JavaScript; 24 per author tier), 3 repeats each with fresh briefs and a new task order: 648 attempts, 432 briefs. No review step. The plan was frozen before the first scored attempt ([plan.json](plan.json)).

## Result

| Arm | Successes | Rate |
|---|---|---|
| N (no brief) | 78/216 | 36% |
| P (pi brief) | 106/216 | 49% |
| O (opencode brief) | 100/216 | 46% |

Task-clustered paired percentile bootstrap, 10,000 resamples, seed 7302; the unit is a task's success rate over its 3 repeats.

| Contrast | Point | 95% interval |
|---|---|---|
| P minus O (Q1) | +0.028 | -0.065 to +0.120 |
| P minus N | +0.130 | +0.037 to +0.222 |
| O minus N | +0.102 | +0.005 to +0.199 |

- **Q1, decided by the frozen rule:** `pi_noninferior` holds (lower bound -0.065 is at least -0.10); `o_better` does not (upper bound +0.120 is not below 0). The interval includes 0, so neither writer is shown to be ahead. The interval is about 0.185 wide, wider than the 0.10 to 0.11 expected before the run.
- **Brief effect:** both lower bounds exceed 0, so a brief effect is claimed; the O minus N lower bound (+0.005) is barely above zero.
- **Against the earlier study:** that study had opencode ahead by 0.069 (pi minus opencode -0.139 to -0.007). Here pi is nominally ahead by 0.028 with a wide interval. The two intervals overlap; the earlier lead was not reproduced.

## Exploratory: by author tier (no decision rule)

| Tier | N | P | O | P minus O (95% interval) |
|---|---|---|---|---|
| easy-moderate (24 tasks) | 33/72 | 41/72 | 47/72 | -0.083 (-0.194 to +0.028) |
| moderate (24 tasks) | 29/72 | 29/72 | 23/72 | +0.083 (-0.097 to +0.278) |
| hard (24 tasks) | 16/72 | 36/72 | 30/72 | +0.083 (-0.069 to +0.250) |
| easy-moderate plus moderate (48 tasks) | - | - | - | 0.000 (-0.111 to +0.111) |

Every interval crosses zero. The earlier post-hoc idea (gap larger on easier tasks, tied on hard) is not supported. Neither brief lifted success on the moderate tier over no brief (29, 29 and 23 of 72); the lift sits in easy-moderate and hard. Tiers are the task author's labels.

## Weight of the brief step (per brief, medians over matched P and O pairs)

| Measure | pi | opencode | pi / opencode |
|---|---|---|---|
| Total tokens | 47,659 | 240,297 | 0.20 |
| Uncached tokens | 9,380 | 27,581 | 0.34 |
| Seconds | 36.9 | 91.4 | 0.40 |
| Tool calls | 10 | 17 | 0.59 |
| Requests | 8 | 13 | 0.62 |

Valid briefs: pi 211/216, opencode 215/216. An invalid brief (empty, timed out, or one that edited files) runs with the no-brief prompt and counts as that arm's attempt.

## Failure sorting (mechanical)

A mechanical file-and-edit-site comparison of each failed patch with the private reference fix, computed blind to arm. It is not the planned one-reader sorting into wrong formula, wrong placement and dropped condition, and it does not separate wrong formula from dropped condition. Reduced per-attempt categories are in [failure-sorting.jsonl](failure-sorting.jsonl).

| Arm | Failed | Did not touch a needed file | Missed an edit site | Right site, wrong content |
|---|---|---|---|---|
| N | 138 | 81 | 7 | 50 |
| P | 110 | 53 | 2 | 55 |
| O | 116 | 77 | 2 | 37 |

As a share of all 216 attempts per arm, not touching a needed file is N 37.5%, P 24.5%, O 35.6%; right site with wrong content is N 23%, P 25%, O 17%. Descriptive only; no test was run on it. Most failures are coordinated-edit misses, where a rule is split across files.

## Machine

From 10,265 samples at 5 seconds: VRAM peak 15,852 MiB (median 15,237); RAM used peak 30,940 MiB (median 28,164). The lowest free RAM in any sample was 1,434 MiB, taken between rows (during a server restart or a brief step); the lowest during any recorded attempt was 2.24 GB, above the 2 GB Basalt guard. No server error or out-of-memory row. Basalt decode averaged 169 tok/s (token-weighted; chunk range 153 to 182) and prefill about 14,200 tok/s (median) over 54 server chunks, 7,657 logged requests, 89.1 million prompt and 5.6 million generated tokens (chunks redone after an interruption may be double counted in these totals).

## Amendments and disclosures

1. **Windows Update restart, 12:29 am on 10 December:** killed the run during repeat 2 of one task. That task's pi brief (return code 1073807364, no words) and its unfinished attempt (no row) were voided; the brief record is in [brief-steps-voided.jsonl](brief-steps-voided.jsonl); the brief and attempt were rerun once.
2. **Unexpected power-off, about 5:00 am:** killed the run during an opencode brief in repeat 2 (no brief record and no attempt); the step was rerun once.
3. **One timeout:** a pi-arm attempt in repeat 2 hit the 720 s wall-clock cap after 7 requests and counts as a failed attempt.
4. **Six invalid briefs kept:** five pi briefs hit the brief timeout (three in repeat 1, one each in repeats 2 and 3) and one opencode brief came back empty. They run with the no-brief prompt.
5. **Calibration gate missed:** three rounds of pool adjustment on 12 unscored dev tasks did not hit the target (no-brief at most 5 of 12 and opencode 6 to 10 of 12): the final round gave N 3/12, P 5/12, O 4/12. The study ran anyway, with the risk disclosed that a low success floor may compress the gap. The scored opencode rate was 46%. Dev results are not in this package.
6. **Failure sorting:** mechanical rule in place of the planned one-reader semantic sorting.

## Limits

One model, one machine, one implementer harness, three repeats; one task author (an AI coding agent) with its own difficulty labels, and a pool hardened over three rounds until about a third of dev attempts passed; briefs from two writers only; no review step; tasks are small, with no large refactors or migrations; Basalt effort "low" is the server default and its per-request effect is unconfirmed. The tier split and the failure sorting are exploratory. Not measured: whether a different implementer would separate the writers.