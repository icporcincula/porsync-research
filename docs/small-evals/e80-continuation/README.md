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

Next, demonstrate an unfinished checkpoint and replay on a seen harder task. Verify all six contexts, exact state restoration, no hidden-data access and repeatable grading before freezing task IDs, arm order and budgets. No replay adapter or six-arm run has been validated. Repeated compaction is deferred.

Public scope covers candidate IDs and reduced development accounting only. Private checkout, task text, patches, model replies and logs excluded. No independent regrading.
