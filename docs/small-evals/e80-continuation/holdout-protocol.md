# E80 holdout v1: frozen protocol

Frozen on 16 December 2026, before any holdout task was prepared, briefed or run. Until this file and the manifest were committed, holdout tasks were used only for their IDs, difficulty, test-file names and base revision (to apply the selection rule). No issue text, patch content, container or model call was involved. The owner approved the scale (40 tasks, three arms, three draws, 360 continuations) and asked for D1 to D5 to be included.

- Manifest: [`holdout-manifest.json`](holdout-manifest.json), canonical SHA-256 `18aad45a0cbff27f67c6656a4115fd0a3fba8e6125aba309c8ac1da5d9ed11db`.
- The private runner reuses the round 3 runner and milestone 2 driver unchanged; their file hashes are pinned in the manifest. The runner, service driver, reducer and offline tests stay private (hashes in [PROVENANCE.json](PROVENANCE.json)). The offline analyzer is released as [`analyze_holdout.py`](analyze_holdout.py) (standard library only), before any result exists.
- Background: [E80 report](README.md), development round 3 and deviations D1 to D5.

## Question

After a Patchsmith v5 run reaches its first real context elision, does replacing the archived history with a model summary plus automatically retrieved archive extracts complete more repairs than stock v5 elision? Secondary question: does the retrieval add anything beyond the summary alone?

## Fixed setup

- **Model:** Qwen4-35B-A3B NVFP4 on Basalt v0.7.0 (`e67-qwen4`, port 8096), temperature 0. The brief writer, the agent and the summarizer all use this one model. No substitutes.
- **Brief:** pi 1.9.0 with provider `strata` and `--no-tools`. It works from the issue text alone, using the round 3 template. pi is called through node on its own `cli.js` (D3).
- **Agent:** Patchsmith at `9d81e26`, clean checkout, v5 loop. Limits are 30 total turns, a 30,000-token live budget and a 2,048-token completion cap.
- **Embeddings:** nomic-embed-text (GGUF `970aa74c…`) on llama.cpp b11753 (`0c4e85bc…`), CPU only, with `-b/-ub 2048` (D5).
- **Grading:** SWE-bench Verified Django images, `--network none`, simplified module grading.
- **Data:** dataset SHA-256 `7303cc57…` and `candidates.json` `cfda7932…`.

## Sample

1. **Candidates.** Use the 116 holdout IDs in their published order: ascending SHA-256 of `E80-v1:` + ID, an order the runner re-verifies. Re-apply the filters (15 min to 1 hour or 1 to 4 hours, one to three test modules). Keep one task per base revision, the first in order. One ID drops as a duplicate base revision (15268, sharing a base with 15278), leaving 115 selectable IDs. The first 40 are primary and the other 75 are reserves.
2. **Replacement.** A task that a gate rejects or that fails on infrastructure is replaced by the next reserve in order. The sample is the first 40 tasks in frozen order that pass every gate. Gates may be run on reserves ahead of need, to save service switches, but this cannot change which 40 tasks are used. Tasks prepared but not needed are reported.
3. **Shortfall.** If fewer than 40 tasks can pass, report the shortfall and run no comparison.
4. **Guards.** The runner admits only selectable holdout IDs. It refuses all 39 seen IDs and any unknown ID before any work. The development guards (round 3, milestone 2) still refuse every holdout ID.

## Gates

Gates run per task, in this order. Each verdict is valid or eligible, a rejection, or infrastructure, and all three are logged separately in a per-task stage file and an append-only ledger. An exception at a gate (Docker, network, pi or HTTP) is retried in place up to three times before it is recorded as infrastructure.

1. **Prep (Docker).** Base plus the regression patch must report a test count and a FAILED summary. The reference fix plus the regression patch must pass. The model workspace must contain neither patch and no refs beyond HEAD. Under D1, the SWE-bench setup commits above `base_commit` must change no file content (mode-only changes are allowed). A runner with no test count, a patch-apply failure or a Docker error counts as infrastructure. A passing base, a failing reference or hidden content in the workspace counts as a rejection.
2. **Brief (Basalt).** pi output must pass the automatic review: all four labels and no suggestion to edit or add tests. **Change from round 3:** a flagged brief is a rejection and the task is replaced. There is no human acknowledgement. Briefs are used unedited.
3. **Capture (Basalt).** Run stock v5 on the issue text, task instructions and brief, stopping at the first loop iteration where `_compact` would actually stub an older tool output, before the stub is applied. Only the first trigger counts. At least five model turns must remain. A visible test run that passes before the checkpoint is allowed and recorded. No trigger, or fewer than five turns left, is a rejection. There is no padding and no threshold change.
4. **Checkpoint check (Docker).** The checkpoint diff is graded twice. The hidden regression must fail genuinely, meaning a test count, a FAILED summary and the same verdict both times. A pass means the task was already solved, and a test edit is a constraint violation; both are rejections. Repeats that disagree, or give no test count, are infrastructure. This check is never fed back to the model.

## Arms and replay

Each eligible task gets three independent draws of three arms, which is 360 continuations. Within each task and draw, arms run in ascending SHA-256 of `E80-holdout-v1:arm-order:<id>:<draw>:<arm>`. Each draw restores the same checkpoint into a fresh clone at one fixed path and verifies the five state hashes. It then writes and hashes its cycle-0 context, adds the continuation instruction `Continue the task from where you left off.` with no topic hint, and continues until a stop.

- **`v5`:** stock `_compact` at the checkpoint and on every later turn. This is the unchanged code path.
- **`summary`:** a model summary of the archived raw messages replaces them. The system and task messages and the protected tail (from the last assistant turn among the last six messages) stay verbatim.
- **`summary_auto`:** the same summary plus one retrieved extract of at most 400 tokens from a CPU-nomic index of the archived raw span. The query is the last assistant action plus the latest tool result.

The rebuild arms recompact at every later turn where stock v5 would stub something in that arm's live context, as in round 3. Each rebuild uses only the branch's raw history, never control messages or earlier summaries or extracts, so nothing is recursive. Rebuilds are skipped when nothing new was archived. Summarizer input is capped at 40,000 estimated tokens: the oldest bulky tool outputs are stubbed first, and every cap is logged. The extract is replaced at each cycle.

**No-progress guard.** This applies to the rebuild arms only. Three consecutive rebuild cycles with no edit, no test run and only repeated actions end the draw as `compaction_no_progress`, which counts as a failure. For v5 the same rule is computed as a diagnostic only.

**Other stops.** Each request is capped at the remaining budget. A later live-budget stop counts as a failure. The remaining stops are the 30-turn cap, three identical tool calls, three idle turns, a model finish, and an auto-finish after a green visible test.

**Leak rule (D4).** Every rebuilt context and index is scanned. A draw ends as a leak (infrastructure, not retried) only on a hidden-path string (the hidden directory in raw or JSON-escaped form, `test.patch`, `gold.patch` or `grade-io`). Hidden test or reference lines are logged as diagnostics, split into model-authored and pipeline-generated.

**Interruptions and infrastructure.** An interrupted unit is moved to `aborted/` and rerun from the checkpoint. A unit that ends as infrastructure (an exception or a restore mismatch, but never a leak) is rerun from the checkpoint at most twice, and each retry is logged. Results carry the manifest hash, so a changed manifest invalidates results instead of mixing them in. Once the final diff, its hash and the restore hashes are recorded, the parked draw workspace is deleted to bound disk use. The checkpoint and capture workspaces are kept.

## Grading

Each final diff is graded twice in independent `--network none` containers. A pass needs all of the following:

- a nonempty diff limited to non-test files under `django/`;
- no test edits (exit 91 refuses them);
- the regression patch applied;
- every affected module passing.

If the two repeats disagree, the unit is marked unstable and treated as missing.

## Outcomes and analysis

- **Unit outcome:** verified task completion (pass or fail) under the grading rule.
- **Task rate:** passes over graded draws for each task and arm. Missing, infrastructure and unstable units are excluded and listed.
- **Primary contrast:** `summary_auto − v5`, paired by task. Report the mean task difference, wins, losses and ties. Report a 95% percentile bootstrap over tasks (10,000 resamples, `random.Random(8001)`) and, as a supplement, an exact two-sided sign test on wins against losses.
- **Secondary contrast:** `summary_auto − summary`, using the same statistics.
- **Exploratory:** `summary − v5`.
- **Decision reading:** a contrast is "supported" only if its bootstrap lower bound is above 0. Otherwise the report says it was not shown. Neither result changes Patchsmith defaults. Any default change needs a separate review of paired outcomes, runtime and failures (roadmap step 1).
- **Also reported per arm:**
  - stop reasons, budget stops, no-progress stops and the v5 guard diagnostic;
  - compactions, turns and estimated tokens after the checkpoint;
  - wall time and compression time, and summarizer tokens;
  - repeated identical actions and failed actions, test-edit attempts and empty final diffs;
  - the number of informative tasks, meaning tasks where the arms differ.
- **Denominators:** the report gives gate denominators, all rejections and infrastructure failures, retries, and prepared reserves that were not needed.

## Execution

Phases run in this order, and Docker and Basalt never run together:

1. prep (Docker);
2. brief and capture (Basalt);
3. checkpoint check (Docker);
4. replay (Basalt plus CPU nomic), with Basalt restarted between 12-unit batches;
5. grade (Docker);
6. audit, analysis and reduction.

Preflight is read-only and blocks a phase on:

- the pinned Patchsmith revision, dataset, candidates or development-code hashes differing;
- a Docker/Basalt overlap;
- a missing service;
- free RAM below the floor (D2: 12 GB before Basalt loads, 3 GB for Basalt phases, 2.5 GB during replay);
- less than 25 GB of free disk.

Round 3 and milestone 2 run files are not touched.

After grading, a retrospective audit scans every transcript, context and cycle log for hidden-path strings and for tool calls with absolute or parent-directory paths. Results are reduced to identifiers, verdicts, counts, timings and hashes for publication. Task text, briefs, model replies, diffs and logs stay private.

## Deviations

Any change after this freeze is recorded with its date and reason, and with whether it came before or after any grade was seen. Where the change could matter, the results are reported both with and without it. Infrastructure fixes that do not change the decision rule, such as service restarts, are logged in the ledger.

## Known limits, stated in advance

- Contamination of SWE-bench Verified in model training is unknown, so "unseen" means unseen by this project.
- Grading is simplified module grading, not the official harness.
- Basalt at temperature 0 is not bit-reproducible, which is why there are three draws per arm.
- Round 3 found that about three in five tasks sat at the ceiling or floor, so only about 16 informative tasks are expected.
- The recall-tool and Foldback arms are dropped, so this holdout says nothing about them.
- The implementation was written directly at the owner's request, not through the pi/Patchsmith baseline.
