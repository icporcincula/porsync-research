# E61 stage B: reasoning budget on the frozen E57 pool (private)

Run 2026-12-01 06:35 to 17:09 on the shared RTX 5060 Ti, local models only, E57 harness and sealed suites, current Patchsmith checkout (`5984826`). Protocol: [amendment 2](e61-amendment-2.md) (set before any request). 360 attempts: 90 tasks x 2 arms x 2 repeats, block order C1, B1, B2, C2. All 360 have rows. No frontier call, no paid API, no push, no publication, no router change.

**Pre-registered decision: `inconclusive_low_baseline`.** The stock arm had only 1 stall attempt in the 40 pre-declared primary tasks (new_script and scorer_summary_repair), under the 6 the rule needs. The rule therefore says nothing about the budget on those families, and neither confirms nor refutes it.

## Results (OBSERVED)

| | C (stock) | B (budget 2048) |
|---|---|---|
| Success, attempts | 162 of 180 (90.0%) | 172 of 180 (95.6%) |
| Truncation (stall code) | 7 | 1 |
| Timeout (900 s) | 4 | 2 |
| Wrong patch | 6 | 4 |
| Server error | 1 | 1 |
| Turns ending `finish_reason: length` | 54 | 12 |
| Task wall time, sum | 5.93 h | 4.60 h |

- Primary families (new_script, scorer_summary_repair): stall 1 of 80 attempts in each arm; stall difference 0.00, 95% task-bootstrap interval -0.04 to +0.04 (10,000 resamples, seed 6161). Success difference +0.025, interval -0.025 to +0.075.
- Controls: no family lower in B than C. single_file_repair 10/10 and test_driven_recovery 10/10 in both; multi_file_change 39/40 in both; scorer_summary_repair 40/40 in both.
- Per family success, C vs B: feature_edge_cases 32 vs 40 of 40, new_script 31 vs 33 of 40.
- Not a regression: pooled success is higher in B (+5.6 points), no control family dropped.

## Post-hoc observation (not part of the decision)

Stock truncations were not in the families I had named as the stall-prone ones. Six of the 7 were in feature_edge_cases (f57-fe-halfeven, flatten, ranges, cronfield; halfeven and flatten in both repeats) and 1 in new_script (ns-bars). The budget arm had 0 in feature_edge_cases and 1 in new_script (ini2json r2). That is a descriptive pattern found after seeing the data, over 7 versus 1 events, with no pre-set test. It is consistent with stage A but is not a confirmation. The `feature_edge_cases` result of 32 vs 40 successes is the largest family difference and belongs to the same post-hoc pattern.

## Cautions

- The decision rule and primary-family choice were set after I had seen the old E57 stock failure codes (disclosed in the amendment); that is why the primary families turned out to be the wrong place to look.
- Block order is C, B, B, C, not randomized; repeats are not independent duplicates (temperature 0 loop, but verdicts still differ run to run).
- Arm C was re-run fresh because Patchsmith changed after E57; the old E57 rows are not used.
- Acceptance is the sealed hidden suite plus boundary scan, not a code-quality or safety result. No diffs were read.
- One model, one budget value, one build, one 90-task pool.
- Both arms also had one HTTP 500 and the same two long tasks (ns-epoch, ns-ini2json) that time out on stock; the budget did not fix those.

## What this licenses

A further, pre-registered test aimed at feature_edge_cases-type tasks would be justified, since the pattern replicates stage A's direction. Not licensed: any default or router change, a confirmation claim, or publication. The public evidence rule (CLAUDE.md) applies if E61 is later published.

Raw rows, transcripts and hashes: git-ignored `the private run directory/` (rows.jsonl, summary.json, freeze.json, campaign.log). E57 and e45 files were not written (`e61_run.py check` ok).
