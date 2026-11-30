# E45 v2 addendum A3: how rejected-by-escalation tasks are reported (private)

Date: 2026-11-24. Analysis-only; no code, log, plan or frozen file is changed.

**Observation.** After the 60-task cohort, 5 tasks are logged `rejected`, all local-arm tasks that escalated: v6g-ranges, v7h-passk, v8g-spiral, v9f-mdtable, v9g-flaky. `auto-verdict-v1` counts any escalation as rejected, so the log shows `clause=tests; failing=tests,escalation`. In that note, `tests` and `verification_pass=false` refer to the LOCAL first-pass test run (`e45v2_run_task.py`, `verification_pass = first_tests_pass and not violations`). The frontier result is recorded separately as `final_result`.

**Facts from the log and artifacts.**
- Frontier recovered 4 of 5: ranges, spiral, mdtable and flaky have `final_result=accepted/none`. Re-running the verification command in the retained workspaces passes (spiral 7/7, mdtable 11/11, flaky 9/9). Post-escalation time was 20-42 s each.
- v7h-passk has no frontier result: `claude -p` hit the subscription limit before running (`usage_stop`, see A2). It is a rejection without a completed escalation.
- Local first-pass failures (`.first-tests.txt`): ranges, spiral and mdtable left no script at the target path (every test failed on a missing file; 10, 7 and 11 failures). flaky failed all 9 tests on output mismatch; pass_at_k failed 7 of 11.
- The three new-script failures stalled at `blocked` after 7 local turns and 4-5 empty turns, 590-1,033 s.

**Reporting rule (analysis only).** The primary table stays the frozen verdict: first-pass accept per category, escalation counted as rejected. The final analysis must also show, side by side per category and overall:
1. first-pass local accept (the frozen verdict);
2. accept after escalation (`final_result=accepted`), reported with v7h-passk excluded as unrun and, separately, counted as failed;
3. wasted local seconds and escalation frontier tokens per escalated task.
The text must not say frontier failed on these tasks; it recovered 4 of 5. It must say the local lane did not finish them alone.

**Not claimed.** The cause of the local stalls (model behaviour, task size, or the 1,200 s cap) has not been investigated from transcripts. No row is edited, re-drawn or re-run.
