# E45 v2 addendum A2: subscription rate-limit pause is not a study stop (private)

Date: 2026-11-24. Authorized by the user ("Yes please", option 1).

**Event.** Task v7h-passk (task_id a55ee6fa) drew the local arm. The local model stopped calling tools (`no_tool_calls`) with no patch; the runner escalated to the frontier arm, and `claude -p` returned the subscription 5-hour limit ("resets 12:30am Asia/Shanghai") with 0 tokens. The runner logged `usage_stop=true`, verdict rejected, exit 3. Two gates then refused every later slot: `e45v2_run_task.py` ("study stop required") and the frozen v1 `e45_assign.assign` ("usage stop recorded").

**Defect.** Both gates treat a usage stop like a safety stop. A rate limit is an infrastructure pause that ends on its own; it says nothing about secrets, destructive actions or protected paths.

**Change (v2 only; no v1 file edited).**
- `scripts/e45v2_run_task.py`: the study-stop check no longer counts `usage_stop`. Secret exposure, destructive action and protected-file violations still stop the whole study.
- `scripts/e45v2_log.py`: inside `v2_mode()` only, `e45_assign.load_log` is wrapped (scoped, always restored) so the v1 assign check does not see `usage_stop`. Slot draws, arms and the log are untouched.
- The runner still exits 3 and prints STOP REQUIRED on a fresh `usage_stop`; the operator stops the run and resumes after the reset. A usage stop never silently continues a batch.
- Test: `test_usage_stop_is_a_pause_not_a_study_stop` in tests/test_e45v2_tooling.py. 96 e45 tests pass.

**No effect on recorded data.** v7h-passk stays logged as rejected (clause=tests, failing=tests,escalation). It is not re-drawn or re-run. The rejection mixes a genuine local failure (`no_tool_calls`, tests failing) with a rate-limited escalation that never ran; the final analysis reports the scorer-summary and overall pass rates with and without this task.
