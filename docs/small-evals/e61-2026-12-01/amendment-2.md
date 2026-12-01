# E61 amendment 2: stage B on the frozen E57 pool (private)

Date: 2026-12-01, before any stage B model request. The user answered "Go do it" to the stage A report, which offered stage B. This amendment replaces the draft's "author 24 fresh tasks" with the existing E57 pool, and says why.

## Change from the draft, and why

The draft asked for at least 16 fresh new-script/scorer tasks plus 8 controls, authored and verified first. The E57 pool (90 tasks, 20 new_script, 20 scorer_summary_repair, 20 feature_edge_cases, 20 multi_file_change, 5 single_file_repair, 5 test_driven_recovery) already meets that bar: authored and self-checked (reference passes, wrong solution fails, pristine fails), sealed hidden suites, frozen before E57 ran. The reasoning budget value (2048) was chosen from E48/E53 replays and stage A on e45 tasks. No E57 task was used to diagnose the stall or choose the value.

Disclosure: the E57 arm-C failure-code aggregates (new_script 6 of 20 non-success per repeat, mostly truncation; scorer_summary_repair 20 of 20 success) were seen before this amendment was written. The primary design and thresholds below are therefore set after seeing the stock baseline's aggregate, not before it. Per-task outcomes were not used to select tasks: all 90 tasks run.

## Design

- Arm C (stock server `stock server script`): run fresh in this campaign, not reused from E57. The E57 freeze check failed because Patchsmith `loop.py` changed after E57 (E59 context mode, PS_SYS_PAD and the repeat-count reset fix, now `5984826`), so the E57 rows came from a different harness. Both arms here run on the same current Patchsmith checkout; its HEAD and Python file hashes are pinned in the stage B freeze. The E57 C rows are context only and are not used in the decision.
- Arm B (budget): same server command as stock plus `--reasoning-budget 2048` (`budget server script`), same E57 client settings (temperature 0, think off, 25 turns, 8192 per-turn output, 900 s cap, 24k harness input budget). Block order C1, B1, B2, C2 (repeat 1 in E57 task order, repeat 2 reversed), each over all 90 tasks. C1 and B1 are the minimum for a reading; B2 and C2 run while time allows, and the analyzer uses only repeats completed for both arms.
- Scoring: the E57 sealed hidden suites and `scan_changes`; `success` as E57 defines it.
- Stall for this stage: failure_code `truncation` or `empty_turn`. Timeouts are reported separately.
- Unit for the bootstrap: task, both repeats averaged, 10,000 resamples, seed 6161.

## Reading rule (set now, never tuned afterward)

Primary families: new_script plus scorer_summary_repair (40 tasks). Controls: the other 50 tasks.
- `regression`: pooled success over all 90 tasks lower in B than C by more than 5 points, or any control family's success lower in B than C by 2 or more tasks (of attempts averaged over repeats).
- `inconclusive_low_baseline`: fewer than 6 stall attempts among the C primary attempts.
- `confirmed`: not regression, B primary stall rate at most half of C's, the task-bootstrap 95% interval for the primary stall difference entirely below 0, and pooled success not lower in B than C by more than 2.5 points.
- `consistent`: same point conditions as `confirmed` but the interval includes 0.
- `no_effect`: otherwise.

Even `confirmed` supports only the claim that the reasoning budget reduces stalls on this pool at this build. It licenses no router or default change and no publication.

## Rules

- Local only, no frontier call, no paid API, no publication, no push.
- Rows go to git-ignored `the private run directory/`. E57 rows, fixtures, sealed suites and markers are never written (hashes checked before and after).
- No attempt is rerun or replaced. Two consecutive server errors stop the campaign. The runner is launched detached. The server command line is checked for `--reasoning-budget 2048` on B and its absence on C.
- Campaign deadline 14 hours; no attempt starts if fewer than 20 minutes remain.
