# Can Gemma handle both roles in local repository repairs?

## December 22, 2026 launch

Gemma 4 26B is writing pi briefs and implementing them through Patchsmith v5. Fifteen of 20 historical tasks qualified for two repeats. Five failed the original visible checks with upstream fixes. Final scores are pending. Qwen and E80 stay off. Defaults are unchanged and E39 remains open.

Before scoring, we set a practical rule for skipping Qwen. Require at least 15 eligible tasks, at least 80% verified in each repeat (12/15 here) and zero scope violations. This cannot establish superiority over Qwen, human acceptance or reliability on unseen tasks.

## Qualification

We checked all 20 previously exposed B3 tickets. Each parent must pass the original visible files and configured suite, then fail the upstream regression. The upstream source fix must pass both original checks as well as the regression and updated suite. Five fixes conflicted with old tests, including one collection failure. We excluded them before scored inference. The remaining seven Click, six Rich and two Marshmallow tasks had matching environment failure lists where historical exclusions applied. Historical deselections use pytest prefixes and can omit additional tests. Project defaults and skips remain in effect. Some tickets suggest a fix.

## Method

One persistent Basalt v0.9.0 server on an RTX 5060 Ti 16 GB serves Gemma 4 26B A4B IT NVFP4-F8. Context is 40,960 with 2,700 cached experts, reproducible mode, frozen tier and drafting off. An excluded addition repair passed a pi, MCP and patch application smoke test.

Each stage uses a fresh parent snapshot. pi 1.9.0 has repository reading and search tools and can only create BRIEF.md. It has 1,500 seconds and an 8,192-token output cap with 2,048 tokens reserved for the answer. A missing, empty or 400-word-or-longer brief fails the attempt. No human rewriting or retries. The implementation gets the ticket, file hints and brief. Patchsmith b309eaa1df726be4a8c021a84b8b622e194fede8 uses native v5 proposal mode via MCP, 30 turns, a 30,000-token live context budget, 600 seconds and original visible checks. Its native client requests thinking off, temperature zero and at most 2,048 tokens per call.

Verification requires a hash-checked proposal applicable to a separate parent snapshot, edits confined to specified files, passing visible tests and passing upstream regression and suite with updated test files. Failures count. No source repository receives the proposal. Repeats share tasks and a server.

## Early observations

On the first attempt pi returned a brief as text without creating BRIEF.md. It counts as a handoff failure. During the second attempt the find tool reported that fd was unavailable. Directory listing and file reads worked. The environment remains fixed. The file guard blocked attempts to create reproduction scripts. A blocked write is distinct from an actual change outside scope.

Run python -B check.py here to recompute eligibility counts from the [exit codes and provenance hashes](eligibility.json). Exit 0 means success, 1 test failure and 2 interrupted collection here. Tickets, source snapshots, tests, transcripts, patches, local paths and runner stay private. The reduced record checks counts only.
