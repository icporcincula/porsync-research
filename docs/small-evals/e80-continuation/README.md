# E80 ? Can a coding agent finish an interrupted repair?

15 December 2026 ? Development pilot only. No scored comparisons, no frozen protocol. [Candidate order](candidates.json) and [pilot accounting](pilot.json).

## What the pilot changed

On a previously seen SWE-bench Verified Django task, the first actual Patchsmith v5 elision came just before **finish**, after a successful test. The estimated prompt crossed 18,000 on turn two but no old output was eligible until turn five. The loop protects the first two and last six messages and replaces older tool outputs longer than 500 characters. Counting threshold crossings or completed work would give misleading evidence of recovery.

The base with the regression patch produced one error in 56 tests. The reference fix passed all 56 in an isolated container. Running Docker and pi together tripped Basalt?s memory guard. We stopped Docker and retried pi with the same model, using the issue alone and no tools. We removed its test-edit suggestion. Patchsmith v5 then proposed one edit in 25.5 seconds, passing the 55 existing aggregation tests on host Python 3.12. Those tests also passed on base. The proposal stayed unapplied and was never graded on the added regression. This is a harness check only. No comparative conclusion follows.

## Prospective design

Use Qwen4-35B-A3B NVFP4 on Basalt v0.7.0, pi briefs and Patchsmith v5, 30 total turns and a 30,000-token live budget. Serialize container grading and inference. Use fresh isolated workspaces. Keep hidden tests, reference solutions and score logs out of the model environment. Pin the worker, harness, tools, image digests, generation settings, embedding model and Foldback version before scoring.

1. Start from SWE-bench Verified Django. Exclude 39 previously inspected instances, including three outside the previous selection lists. Restrict to 15 min?1 hour or 1?4 hour difficulty and one to three Python test modules from the test patch. Order the 116 remaining IDs by ascending SHA-256 of UTF-8 `E80-v1:` plus ID. This is a local holdout only. Training contamination is unknown.
2. Use seen tasks for development. For evaluation, take the first 40 eligible distinct base revisions in order. Validate base regression failure and reference success in fresh containers. Log each rejection and infrastructure error separately. If fewer than 40 qualify, report the shortfall and stop before comparisons.
3. Capture the first point where v5 would actually remove an older tool result, before that removal. Require no successful test run yet and at least five model turns left. Offline-check the checkpoint against the hidden regression in an independent copy. Exclude already solved patches. Never feed this check back. Keep short tasks, non-triggers and completed cases in the eligibility denominator. Avoid padding or lowering the threshold to fill the sample.
4. Restore identical files, messages, call IDs, tool state, retry counts, remaining turns and task constraints for every arm. Verify replay hashes. Send the same continuation instruction with no topic hint. Compare full history, stock v5 elision, native Foldback with its default brief, a model summary, that same summary plus automatic semantic retrieval, and that summary plus a hinted recall tool. Use a single intervention. Keep system, task and recent complete tool exchanges intact. Count later live-budget stops as failures. Report any native wrapper or trigger differences.
5. For retrieval use only archived pre-checkpoint messages. Query automatic retrieval with the last assistant action and latest tool result, excluding the original task and hidden data. Use CPU nomic-embed-text and a 400-token total extract budget. Give the tool arm the same index and cap with one optional model query, charged to its turn budget. Record use, latency and redundancy. The tool comparison includes the hint and decision cost.

## Outcomes and launch gates

Primary paired contrast is summary plus automatic retrieval minus stock v5 on verified task completion. Require a nonempty allowed source diff, unchanged tests, passing regression and existing affected modules in an independent container. This is simplified module grading. Report wins, losses, ties and a task-paired 95% bootstrap interval (10,000 draws, seed 8001). Treat all other comparisons as exploratory. No promotion from a pilot. Count repeated identical failed actions, constraint violations, tokens, elapsed time including compression and retrieval, and budget stops. Publish denominators and failures.

Next, demonstrate an unfinished checkpoint and replay on a seen harder task. Verify all six contexts, exact state restoration, no hidden-data access and repeatable grading before freezing task IDs, arm order and budgets. Repeated compaction is deferred. Milestone 2 below validates the replay adapter on one seen task; round 3 below sets up repeated compaction.

## Development milestone 2 (16 December 2026)

Seen task only, harness validation only. No holdout ID was run, nothing is scored and nothing is frozen. [Reduced accounting](milestone2.json). The driver, run files, task text, patches, model replies and logs stay private.

**Task.** `django__django-13128` (1–4 hours, Django 3.2, one test module, previously inspected). Image digest `sha256:5d3032e4…`. In `--network none` containers, base with the regression patch gave 7 errors in 143 tests and the reference passed. Base, reference and a test-file edit were each graded three times, twice and once. Normalized log hashes matched, and the test edit was refused (exit 91). The host workspace had neither patch applied and no refs beyond its baseline commit. The visible module passed on base with host Python 3.12 (143 tests).

**Checkpoint.** pi wrote the brief from the issue text alone, with no tools, and it was used unedited. Patchsmith (local development revision `9d81e26`, unchanged v5 loop) ran with a wrapper around stock `_compact`. The first real elision came at turn 5, with an estimate of 26,595 against the 30,000 budget and 26 turns left. Four turns of reads had run, with no edit and no model test run, so the checkpoint is eligible. In an independent container the hidden check failed with the same 7 errors, so the task was not already solved. The wrapper read the loop's locals, so Patchsmith itself is unmodified.

**Restore and replay.** The state covers messages, tools, call counters (repeat and read counts), adjustment, idle and green counters, turn counters, budget, completion cap, environment and full Session file state. It is hashed in five parts, including the Git tree of the workspace. Each arm restored into a fresh clone at the capture path and matched every hash before continuing. An offline scripted-client test stopped a stock run at its first elision and serialized it through JSON. It then restored and resumed the run, giving a byte-identical transcript and identical request hashes, final tree and counters to an uninterrupted run, and it detected a one-character tampering. Tracebacks contain the workspace path, so all arms use one path.

**Six contexts.** Each kept the system and task messages and the last six messages starting at an assistant turn, then added the same continuation instruction. Only turn 1 (one read and one grep) was archived. Estimated prompts were full 26,620, v5 25,178, Foldback 25,151, summary 25,879, summary plus retrieval 26,308 and recall tool 26,020.

The leak scan checked 10 test and 9 reference lines that appear nowhere in the base workspace. It also checked hidden-path strings. It covered every context, the retrieval index, the checkpoint harness text, tool outputs and assistant messages, and found no hits.

**Replay.** All six arms continued from the restored state, and all six hit the live budget after 2–6 turns. v5 and Foldback edited `expressions.py`. No arm passed independent grading, and both grading runs of each diff gave the same verdict and log hash. The recall arm did not call `recall`. Replaying v5 and Foldback a second time gave the same outcomes and turn counts, but the transcripts differed. Foldback's final diff also differed, though v5's matched. Basalt at temperature 0 is not bit-reproducible here.

### Development changes found

- Clone with `core.autocrlf=false`. A system-level `autocrlf=true` turned all 3,450 tracked files into diffs in the first capture, which was discarded.
- Host tests need `PYTHONPATH=.`, forwarded via `PS_ENV_PASSTHROUGH`.
- Native Foldback `fold()` left this chat unchanged because it fit Foldback's own count (characters / 3). Forced, it compressed the 48,600-character task message and shortened the tail. It also folds whole user turns, and the agent loop is a single turn. The wrapper therefore closes the archived span with the continuation message, forces `compact` (`tailShare` 0) to the v5 archived size by Foldback's counter, and asserts nothing else stays in its tail. It then places `rebrief` (600 cap) inside the continuation. This is a native trigger and wrapper difference.
- The first summary used up its 1,800-token cap on reasoning and was longer than the archive. The cap is now 6,000 with `finish_reason` recorded, and the word limit is about a quarter of archived tokens (80–900, 348 words here).

### Blockers before any freeze

1. **Headroom.** The 14,000-character v5 preload made the task message about 16,000 tokens. The first eligible elision therefore landed at 89% of the budget, with one turn archived. A single intervention leaves about 3,000–5,000 tokens, so every arm stops on budget whatever it contains. That is a floor effect, not a contrast. A decision is needed: allow repeated compaction, re-target the checkpoint, or accept that this task family mostly measures budget stops. It changes the protocol and needs approval.
2. **Thin archive.** Six of eleven messages are protected as tail, so the arms differ only in how one read-and-grep turn is shown. Seen-task development cannot show whether the 116 holdout candidates trigger later with more history.
3. **Eligibility rule.** Visible modules usually pass on base, so a test run before any edit disqualifies a checkpoint under "no successful test run". Keep or narrow this before freezing. It decides the denominator.
4. **Replay variance.** Continuations differ run to run at temperature 0. Restoration is exact, but outcomes are stochastic. Repeats per arm, or an accepted single draw, must be decided.
5. **Open items.** Eligibility rates on other seen harder tasks, recall-tool use, constraint-violation counting, and pinning the summary prompt and Foldback wrapper hashes. `django__django-10554` is prepped but was not run. The reference passed 27 tests. On base, the runner crashed while printing a failure and gave no test count, so the validation rule must decide whether that counts as a regression failure.

Public scope covers candidate IDs and reduced development accounting only. Private checkout, task text, patches, model replies and logs excluded. No independent regrading.

## Development round 3 (planned, 16 December 2026)

The pilot was run the same day; results are in the next section. The text below is the plan as written before the run.

Setup only. Nothing below has run on a model or in Docker, nothing is scored and nothing is frozen. Seen tasks only; the 116 holdout IDs are refused. [Manifest](round3-manifest.json) (planned selection, schedule, pins and rules). The runner reuses the milestone 2 helpers unchanged. The runner, its offline tests and all run files stay private.

This round answers the milestone 2 blockers as follows. These are development choices, not a frozen protocol.

- **Headroom:** repeated compaction after the checkpoint, as described below.
- **Eligibility:** a passing visible test before the checkpoint is allowed and recorded. The hidden regression must still fail on the checkpoint diff.
- **Variance:** three independent draws per arm.
- **10554:** counted as an infrastructure failure.

The thin-archive concern stays open until other seen tasks are captured.

**Selection.** Start from the 39 seen IDs. Apply the holdout's filters: 15 min to 1 hour or 1 to 4 hours, and one to three test modules. Drop `django__django-10554`, whose base runner crashed with no test count. Put `django__django-13128` first, then order by ascending SHA-256 of UTF-8 `E80-dev3:` plus ID. Nineteen pass the filters. The primary five are 13128, 16560, 11138, 15280 and 13343. The other 14 are reserves, used in order only to replace a task that is rejected or fails on infrastructure. A guard checks every ID positively before any file, container or model call. It must be a seen ID, not a holdout ID, in the dataset and in this round's ordered list. The guard also checks the manifest's IDs, selection and schedule against the rule and pins the dataset and candidates.json hashes. Offline tests show all 116 holdout IDs, unknown IDs, 10554 and seen-but-unselected IDs are refused, including a tampered manifest, before anything is created.

**Gates and accounting.** Rejections and infrastructure failures are recorded separately in a per-task stage file and an append-only ledger. Each one triggers the next reserve. Non-triggers stay in the denominator.

- **Prep.** In fresh `--network none` containers, base with the regression patch must report a test count and FAILED, and the reference must pass. A runner with no count, a patch failure or a Docker error is infrastructure. A passing base, a failing reference or hidden content in the workspace is a rejection.
- **Brief.** pi 1.9.0 writes the brief from the issue alone, with no tools, using the milestone 2 template. The tests confirm the template reproduces the 13128 prompt exactly. An automatic review requires the four labels and no test-edit suggestion. A flagged brief waits for a person's review.
- **Capture.** Run stock v5 until the first loop iteration where `_compact` would stub an older tool output, and capture before it does. Only the first trigger counts. At least five turns must remain. No trigger, or fewer turns, is a rejection.
- **Checkpoint check.** The checkpoint diff is graded twice. The hidden regression must fail genuinely (test count, FAILED, same verdict both times). A pass means already solved, and a test edit means a constraint violation; both are rejections. 13128 reuses its milestone 2 prep, brief and checkpoint, copied and hash-checked.

**Schedule.** For each eligible task, there are three draws of all six arms, at most 90 continuations. Within each task and draw, arms run in ascending SHA-256 of `E80-dev3:arm-order:<id>:<draw>:<arm>`. Each draw restores the same checkpoint into a fresh clone at one fixed path. It verifies the five state hashes, writes and hashes its cycle-0 context, continues, then parks the workspace. Draws are independent: cycle-0 summaries and folds are regenerated per draw. Limits stay at 30 total turns and a 30,000-token live budget. Each request is capped at the remaining budget, and a later budget stop counts as a failure.

**Repeated compaction.**

- `full` is never compacted.
- `v5` runs stock `_compact` on every later turn, using the unchanged code path. Offline, this arm reproduced an uninterrupted stock run request for request.
- The four rebuild arms (Foldback, summary, summary with automatic retrieval, summary with the recall tool) rebuild at every later turn where stock v5 would stub something in that arm's own live context.

Each rebuild reads only that branch's raw history: the checkpoint messages plus every raw message the branch added. Control messages (the continuation and "use a tool" nudges), recall exchanges and earlier summaries, folds or extracts are never summarized or indexed, so nothing is recursive. The system and task messages stay verbatim. The tail from the last assistant turn among the last six messages stays verbatim, so tool exchanges are kept whole; any drift between the tail and the raw history aborts the draw.

Cycle 0 matches milestone 2. At later cycles the Foldback brief goes into the digest message, because no new continuation is added. Summarizer input is capped at 40,000 estimated tokens of raw archive. Above the cap, the oldest bulky tool outputs are stubbed first, and the change is logged.

The no-progress guard covers rebuild arms only. If three consecutive rebuild cycles each contain no edit, no test run and only actions already in the branch history, the draw ends as `compaction_no_progress`, counted as a failure. This is the post-compaction re-read loop. For the v5 arm, the same rule is computed as a diagnostic and never stops it. Rebuilds also skip when nothing new was archived. They are otherwise bounded only by the turn cap, at most one per turn.

**Retrieval.** Each cycle rebuilds the index from that cycle's raw archived span. Index units use the milestone 2 split and CPU nomic embeddings, cached by unit text.

- **Automatic retrieval:** one extract per cycle, at most 400 tokens, replacing the previous extract. The query is the last assistant action plus the latest tool result.
- **Recall tool:** at most one call per cycle, with a 400-token cap and the same index, charged as a model turn. A second call in the same cycle is refused. The hint is part of the arm.

Each call logs use, latency and units already visible.

**Logging and costs.** Every draw records:

- cycles: turn, kind, prompt before and after, archive hash, summary usage and seconds, embedding and query time, extract size, skips and stops;
- outcome and stop reason, turns, estimated tokens and wall time including compression;
- repeated identical actions, repeated identical failed actions and test-edit attempts;
- recall use, the final diff hash and files, and a leak scan of every rebuilt context and index against the hidden test and reference lines and hidden-path strings. A hit ends the draw as infrastructure.

An interrupted unit is moved to `aborted/` and rerun from the checkpoint, and the ledger records it. Results carry the manifest hash, so a changed manifest invalidates rather than mixes them.

**Grading and analysis.** Each final diff is graded twice in independent containers. A pass needs a nonempty diff limited to non-test files under `django/`, no test edits (exit 91), the regression patch applied and all affected modules passing. Disagreeing repeats are marked unstable and treated as missing. The analysis computes each task's success rate per arm over three draws. The development contrast is summary plus automatic retrieval minus v5, paired by task, with wins, losses and ties by task. It adds a 95% bootstrap over tasks (10,000 draws, seed 8001) and lists budget stops, no-progress stops, compactions, tokens, test-edit attempts and every missing unit. With five seen tasks this is exploratory and promotes nothing.

**Phases.** The phases run in this order: prep (Docker), brief and capture (Basalt), checkpoint check (Docker), replay (Basalt and CPU nomic) and grading (Docker), then analysis. Docker and Basalt never run together. A read-only preflight blocks a phase when its services are wrong. A dry run lists the units without creating anything. Each phase resumes from its ledger, and Basalt is restarted about every four tasks.

**Verified offline (16 December).** 22 scripted tests passed, covering:

- selection, the guard and manifest tamper refusal;
- deterministic scheduling (90 units, every arm in each block, varying order);
- the prep, capture, checkpoint and grading gates, plus 10554 reclassified as infrastructure from its milestone 2 record;
- stock v5 fidelity and at least two rebuild cycles in every rebuild arm, with no recursion or control text in any summarizer, Foldback or index input;
- recall once per cycle, extract caps, the no-progress stop and leak aborts;
- fixed-path isolation and exact restore, restore mismatches recorded as infrastructure, and test-edit counting;
- an end-to-end runner with a reserve replacement, an interrupted unit, a stale workspace, resume without rerunning finished units, grading and analysis, plus bootstrap reproducibility.

The milestone 2 selftest still passes. Real dry runs listed the five prep tasks and zero replay units. Preflight correctly blocked: Docker off and Basalt loaded for Docker phases, and CPU nomic down for replay.

**Gaps before launch.**

- No model, container, pi or Foldback call ran this round. The real backends are covered only by dry runs.
- The pi command line is reconstructed from milestone 2's recorded settings.
- Rebuild arms may call the summarizer almost every turn, up to roughly 1,100 calls across 45 summary-arm draws.
- The Basalt server context limit for 40,000-token summary inputs is unverified.
- The thin archive, the overall eligibility rate and the remaining open items from milestone 2 stand.
- The setup code was written directly, not through the pi/Patchsmith baseline. No Patchsmith proposal was applied.

Public scope for round 3 is the planned protocol and the manifest only. No run, transcript, task text or result exists yet.

## Development round 3 results (16 December 2026)

Development pilot on previously seen tasks. It is exploratory and promotes nothing. No holdout ID was touched and nothing is frozen. [Reduced results](round3-results.json) (identifiers, verdicts, counts, timings and hashes; no task text, briefs, model replies, diffs or logs) and [offline analyzer](analyze_round3.py) (standard library only; `python analyze_round3.py round3-results.json --check` recomputes the task-paired analysis and checks it against the saved block). The runner, its tests and all run files stay private. Results carry the round 3 manifest hash `c7bbf88e…`, unchanged from the planned setup.

**What ran.** Prep (Docker), brief, capture (Basalt), checkpoint check (Docker), replay (Basalt and CPU nomic on :19215), grading (Docker), then analysis. Docker and Basalt never ran together. All 90 continuations completed and all 90 final diffs were graded twice. Both repeats agreed every time, so no unit is unstable or missing. Basalt (owner `basalt`, `e67-qwen4`, v0.7.0 binary) was restarted between 12-unit batches. Embeddings came from llama.cpp b11753 (hash `0c4e85bc…`) on CPU (`--device none -ngl 0`), with the same nomic GGUF (`970aa74c…`) as milestone 2. The services ended as they started: Basalt loaded, Docker and nomic stopped.

**Tasks.** Eight seen tasks were prepped to fill five slots.

- Valid: 13128 (imported from milestone 2), 16560, 15280, 15814 (first reserve) and 14011 (second reserve).
- Rejected (reference fails the affected module): 11138, where 3 `timezones.tests` serialization failures remain with the reference applied, and 13343, where a `test_content_saving` error remains. Both are rejections under the pinned rule, not infrastructure.

All five briefs passed the automatic review. I also read each one: all reason from the issue and none suggests editing tests. All five tasks captured at turn 4 or 5, with estimates of 22,670 to 26,595 tokens against the 30,000 budget and 26–27 turns left. Every checkpoint diff was empty (reads only). The hidden regression failed twice with identical logs on each.

**Deviations, all before any grade was seen.**

- **D1, prep check.** SWE-bench images put an empty "SWE-bench" setup commit on top of `base_commit` (15814's changes only file modes, 6,627 files). The milestone 2 flag `head_parent_is_base_commit` was therefore false for every new task, so prep rejected 16560 and 15814 as "hidden content". It is replaced by: `base_commit` is an ancestor and the setup commits change no file content (blob hashes compared). Both were re-gated from their saved container results and logged as `reclassified`. The test and reference patches were confirmed absent in both.
- **D2, RAM floor.** A loaded Basalt holds about 19.6 GiB and leaves about 3.5 GB free. The runner's 4 GB preflight floor would block every Basalt phase. The 12 GB launch floor was met before loading (17.7 GB available). Basalt phases ran with a 3 GB floor, and replay with 2.5 GB while nomic was loaded. No memory-guard trip occurred.
- **D3, pi invocation.** Calling `pi.cmd` sends the prompt through cmd.exe, which cuts an argument at its first newline. pi received only the instruction line and none of the issue. Three briefs were flagged. A fourth (16560) passed review only because pi echoed an empty four-label template. All four were moved to `aborted/`, logged as `invalidated`, and regenerated by calling node on pi's own entry point with stdin closed. The 13128 brief came from milestone 2.
- **D4, leak scan.** On 16560, seven rebuild-arm draws aborted as "leaks". The matched strings were reference lines such as `violation_error_code = None`, a parameter the issue names. Six were already in the branch's own raw history, written by the model. One came from the summarizer, which never saw hidden data. No hidden-path string was ever hit, and the scan never re-checks `full` or `v5` after cycle 0, so the rule aborted rebuild arms exactly when they converged on the fix. A draw now ends as a leak only on a hidden-path string. Hidden-line matches are logged as diagnostics, split into model-authored and pipeline-generated. The path check also had a gap: it searched JSON text, where Windows backslashes are escaped. It now checks the escaped form too. The seven units, plus one interrupted when the loop was stopped, were moved to `aborted/` and rerun from the checkpoint. A retrospective audit of all 90 draws found no hidden-path, `test.patch`, `gold.patch` or `grade-io` string, and no tool call outside the workspace.
- **D5, embeddings.** The nomic server's physical batch was 512 tokens. Two 16560 `summary_auto` retrieval queries (1,500 characters of code, 525 tokens) got HTTP 500. The same binary and model were restarted with `-b/-ub 2048`, and the two units were rerun from the checkpoint.

The private offline tests now number 23 and cover D1 and D4. All pass, as does the milestone 2 selftest.

**Results.** Passes over three draws (pass/graded):

| Task | full | v5 | Foldback | summary | summary + auto | summary + tool |
|---|---|---|---|---|---|---|
| 13128 | 0/3 | 0/3 | 0/3 | 0/3 | 1/3 | 0/3 |
| 16560 | 0/3 | 0/3 | 0/3 | 0/3 | 2/3 | 0/3 |
| 15280 | 0/3 | 0/3 | 0/3 | 1/3 | 0/3 | 0/3 |
| 15814 | 1/3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| 14011 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| **Total** | 1/15 | 3/15 | 3/15 | 4/15 | 6/15 | 3/15 |

The development contrast, summary plus automatic retrieval minus v5 and paired by task, is +0.20. That is 2 wins, 0 losses and 3 ties, with a 95% bootstrap interval over tasks of 0.00 to 0.47.

Sensitivity check:

- All three 16560 `summary_auto` draws would have been aborted under the pre-D4 leak rule. That rule was dropped after seeing the leak events, though before any grade.
- One of those draws (d2) passed on its D5 rerun.
- Excluding 16560, the contrast is +0.08 (1 win, 3 ties; 0.00 to 0.25).

Exploratory: summary − v5 has interval 0.00 to 0.20, summary + auto − summary has −0.13 to 0.40, and Foldback − v5 and tool − v5 are both 0.

Only three tasks separate the arms. 15814 sits at the ceiling for every compacting arm, and 14011 at the floor for every arm.

| | full | v5 | Foldback | summary | + auto | + tool |
|---|---|---|---|---|---|---|
| Live-budget stops | 12 | 3 | 0 | 0 | 0 | 0 |
| Repeated-call stops | 0 | 3 | 5 | 3 | 1 | 3 |
| 30-turn cap | 0 | 1 | 2 | 1 | 3 | 2 |
| No-progress stops | – | – | 0 | 0 | 1 | 0 |
| Empty final diffs | 11 | 5 | 5 | 5 | 4 | 3 |
| Compactions | 0 | 144 | 135 | 117 | 116 | 99 |
| Turns per draw after checkpoint | 3.7 | 13.5 | 12.5 | 11.9 | 13.1 | 11.7 |
| Wall seconds per draw | 22 | 84 | 64 | 189 | 176 | 152 |
| Compression seconds per draw | 0 | 0 | 1 | 129 | 121 | 101 |
| Summarizer tokens (15 draws) | 0 | 0 | 0 | 1.60M | 1.53M | 1.13M |
| Test-edit attempts | 0 | 1 | 0 | 0 | 1 | 0 |

The remaining stops are model-initiated finishes or auto-finishes after a green test. The stock v5 arm would have tripped the no-progress rule in 2 draws, a diagnostic only. The recall tool was called twice in 15 draws, so that arm mostly tests the summary plus the hint. Of the 33 failures for an empty diff, 11 come from `full` budget stops. One `summary_tool` diff broke the test runner (no test count), and every other failure ran the regression and failed.

**Reading.** Repeated compaction removes milestone 2's floor effect. Every rebuild arm finished without a live-budget stop, while `full` stopped on budget in 12 of 15 draws. The largest archive in each rebuild draw had a median of 21.5 messages, ranging from 3 to 58. The thin-archive concern applies only to the first cycle. Summary plus automatic retrieval had the most passes, but the contrast rests on two tasks, one of which depends on D4. That is consistent with no effect as much as with a useful one. It is not evidence for promotion, and five seen tasks cannot settle it.

**Next step (needs a decision).** Fold D1–D5 into a frozen protocol before any holdout run. Then choose the scale. About three in five development tasks were at the ceiling or floor, so 40 holdout tasks would give roughly 16 informative ones. Six arms × three draws × 40 tasks is 720 continuations, about 33 hours at about 2.7 minutes each. A trimmed holdout keeping v5, summary and summary + auto (the primary contrast, plus a check on what retrieval adds over the summary alone) is 360 continuations, about 16 hours. Either way it is a protocol decision for the user. Recall-tool use is too rare to test as designed.

**Limitations.** These are seen tasks, chosen by a rule but previously inspected. Contamination is unknown. Temperature 0 on Basalt is not bit-reproducible, which is why there are three draws per arm. Grading is simplified module grading. The pass rule needs every affected module to pass, which is why 11138 and 13343 were rejected. D4 changed a safety rule mid-run, and D5 changed the embedding server batch for the last two units. The work was done directly at the user's request, not through the pi/Patchsmith baseline. No proposal was applied to any real project.

Public scope for round 3 results: the reduced results file and the offline analyzer. Task text, briefs, prompts, model replies, summaries, transcripts, diffs, test logs and the private runner are excluded. Re-running the analyzer reproduces the published analysis but does not regrade anything.

## Holdout v1 (frozen 16 December 2026, not run)

The [frozen protocol](holdout-protocol.md), [manifest](holdout-manifest.json) and [offline analyzer](analyze_holdout.py) were published before any holdout task was prepared, briefed or run. 40 eligible unseen tasks, taken in the published candidate order with reserves replacing gate rejections; stock v5, summary and summary plus automatic retrieval, three draws each (360 continuations). Primary contrast: summary plus retrieval minus v5; secondary: minus summary alone. D1 to D5 from round 3 are part of the protocol. No results yet.
