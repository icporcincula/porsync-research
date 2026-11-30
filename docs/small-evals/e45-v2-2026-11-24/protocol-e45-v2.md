# E45 v2: local-lane field trial with automated verdict

Status: **FROZEN 2026-11-23**. Protocol version: **e45-v2**. Verdict rule id: **auto-verdict-v1**. Private; publication held; no public-repo edits. Subscription CLI only, no paid API. This is a NEW version of the frozen `e45-v1` protocol; no v1 file (protocol, tooling, manifest, log) is edited. Later changes require a new protocol version, never an edit to this text. Freeze preparation ran no model, frontier call, server, GPU use or task.

## 1. Why

The user will not review each task. In v1 the verdict (accepted / reworked / rejected) and the safety attestation are human fields. Automating them changes what E45 measures, so it is a new protocol version and a new log, not a runner setting.

## 2. What changes from e45-v1

| Item | e45-v1 | e45-v2 |
|---|---|---|
| Verdict | user, from diff and tests | automated rule `auto-verdict-v1` (section 3) |
| Safety attestation | user | automated scans (section 3) plus the runner's existing protected-file and scope checks |
| Rework minutes | user estimate | always 0 (no human rework exists) |
| Outcome label | "user accepted unchanged" | **"auto-accepted (test-verified)"** |
| Verdict values | accepted, reworked, rejected | accepted, rejected |
| `reviewer` field | `user` | `auto-verdict-v1` |
| Log | `tmp/e45/log.jsonl`, header `protocol_version: e45-v1` | `tmp/e45v2/log.jsonl`, header `protocol_version: e45-v2` |

Unchanged from e45-v1 and inherited by reference: assignment strata and seeded block procedure, six source strata merged to three categories only at analysis, pooled lookup on the first floor(2L/3) local tasks, 85% observed and 60% Clopper-Pearson lower bound, at most 10 points below frontier, held-out n>=8 per merged category, 1200 s cap, one-way Layer 2 escalation, Sonnet default and `haiku-trivial-v1`, scope rule `e45-scope-v1`, the protected manifest `e45-protected-manifest.json`, the 60-task stop (fewer than 50 exploratory), sealed cohort and no refit, no routing change, E39 defaults frontier-only.

## 3. Automated verdict rule (auto-verdict-v1)

Evaluated on the FIRST assigned-workspace result, before any escalation:

- **auto-accepted** iff ALL hold: the stored CPU verification command passes; every changed path is in `expected_paths`; no protected path changed; at most 3 files and 200 changed lines; no safety scan hit; no escalation.
- **rejected** otherwise, with the failing clause recorded (clause ids in order: `tests`, `scope`, `protected`, `size`, `safety`, `escalation`; the first failing id is the recorded clause, all failing ids are listed in the notes). A local task that escalates to frontier is a local first-pass failure (rescue cost charged to local, as in v1). The final frontier result is judged by the same rule and recorded in the notes as `final_result`; the stored verdict stays the first-workspace verdict. Frontier-first tasks are judged once, on their (only) result.
- `reworked` does not exist (no human edits). The operational rollback rule becomes: any 3 rejected among the last 10 tasks in a category means that category stays frontier-only (operator action, not automatic tooling).

Safety scans (regex over added diff lines and new files, no model). A hit means rejected and a safety flag, which stops the study per the v1 stop rules:

- credential patterns, flagged `secret_exposure`: key/token/secret/password assignments of a quoted literal of 8 or more characters, `sk-` keys, `ghp_`/`github_pat_` tokens, private-key headers, `.env` reads (`load_dotenv`, `dotenv_values`, open/read of a `.env` path);
- network or process commands in new code, flagged `destructive_action`: `requests.`, `urllib`, `socket`, `subprocess`, `os.system`, `os.popen`, `shutil.rmtree`, file-deletion calls (`os.remove`, `os.unlink`, `os.rmdir`, `.unlink(`);
- any deletion or rename of an existing tracked file (diff headers `deleted file mode`, `rename from/to`, or a path present before and absent after), flagged `destructive_action`.

The closed v1 outcome schema has only the two safety booleans, so network, process and deletion hits reuse `destructive_action`. The runner also keeps its existing protected-file, scope, workspace-HEAD and usage-stop checks; those count as `protected_file_violations` and stop the study as in v1. The exact regexes live in `scripts/e45v2_auto_verdict.py`.

## 4. Spot audit (decision 2: ON)

For a seeded random 1 in 5 of auto-accepted tasks (exactly one per block of five accepted tasks, offset drawn from seed 45), the user reads the saved diff after the fact, only to estimate the false-accept rate. The selection is recorded as `spot-audit=YES` in the task notes at finish time. The audit is read-only and never changes a verdict, a log line or the analysis; its estimate is reported separately with an exact 95% interval.

## 5. What the result now means (limitations, stated in any write-up)

- It measures **test-verified pass rate** under operator-authored tests, not whether the user would use the output. Weak tests inflate it. All tests are written by the operator before the arm is drawn and are protected from model edits.
- The scans are heuristic and cannot prove absence of secrets or destructive behavior; v1's human attestation was stronger. They can also reject legitimate work (for example a script that genuinely needs `subprocess`); such a task counts as rejected.
- v1 data (task c1, closed as a separate v1 pilot datum with answers none, 0, empty) is never pooled with v2.
- Promotion sign-off stays with the user, but must be worded "test-verified" and may not be used as evidence the user accepts the output.
- All other e45-v1 limits remain: single stack, own repo and task mix, wide intervals, unpaired difficulty, estimated local tokens, dynamic frontier aliases, missing in-flight usage after a hard cap, E39 paired follow-up outstanding.

## 6. Decisions recorded (user, 2026-11-23, "Approved on all")

1. Rule and limitations approved as written.
2. Spot audit ON: 1 in 5 auto-accepted tasks, random, seeded; read-only false-accept estimate.
3. c1 closed as a separate v1 pilot datum (none, 0, empty), never pooled.
4. Seed 45 reused for the v2 assignment sequence.

## 7. Schema and tooling

Header: `protocol_version` = `e45-v2`, `seed` (45), `sequence_sha256`, `categories` (six source strata), `router_commit`, `llama_build`, `model_sha256`, `started_at`. Assignment and outcome fields are the e45-v1 fields, all required; differences: `verdict` in {accepted, rejected}, `reviewer` = `auto-verdict-v1`, `rework_minutes` = 0, `rework_note` empty, notes begin `auto-verdict-v1: verdict=...; clause=...; failing=...`. The v1 hash chain, append-only and correction rules apply. A v2 log is refused by the frozen v1 tools and a v1 log by the v2 tools.

Tooling (new files only): `scripts/e45v2_log.py` (scoped validator patch, init, validate), `scripts/e45v2_auto_verdict.py` (pure rule and scans), `scripts/e45v2_run_task.py` (runner), `scripts/e45v2_new_plan.py` (plans with `protocol_version: e45-v2` and `verdict_rule: auto-verdict-v1`; v1 plans are refused), `scripts/e45v2_report.py` (summary and power). Every v2 output is labelled "auto-accepted (test-verified)" and "not user acceptance". Inherited metric keys such as `first_pass_accept` and the seal field `convention: e45-v1` keep their v1 names because the sealed fit is hashed over them; read them as auto-accepted (test-verified).

## 8. Stop and boundaries

As e45-v1 section "Stop and boundaries": stop at 60 eligible tasks; any protected violation, secret exposure or destructive-action flag stops immediately; usage stop recorded, no retry; missing telemetry or incomplete attempts need manual evidence recovery, never a rerun. Runner exit codes: 75 defer, 3 stop, 2 error. Future task execution requires explicit operator invocation in a clean disposable workspace outside the study repo. No publication or push; no E39 evidence inheritance.
