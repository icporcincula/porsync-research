## Final results, December 22, 2026

The corrected Gemma-only pi and Patchsmith setup did not meet its preset rule. It verified 8 of 15 tasks in the first repeat and 7 of 15 in the second, against a minimum of 12 in each. No applied change went outside the named files. Gemma alone is not sufficient, under this rule, to skip the Qwen comparison. No Qwen run was made. No default change. E80 stays stopped and E39 remains open.

| | Repeat 1 | Repeat 2 |
|---|---|---|
| Verified (minimum 12) | 8/15 | 7/15 |
| Wrong fix | 4 | 3 |
| Turn limit, no patch | 2 | 1 |
| No usable brief, no coding attempted | 1 | 4 |
| Applied changes outside named files | 0 | 0 |
| Brief delivered as file / message / rejected | 11 / 3 / 1 | 11 / 0 / 4 |
| Patchsmith refused writes (outside scope / test file) | 17 / 2 | 6 / 2 |
| Refused finishes with no net edit | 3 | 2 |
| Status done but hidden tests failed | 4 of 12 | 2 of 10 |
| Status done, hidden passed, full suite failed | 0 | 1 |
| pi grep failures (ripgrep missing) | 6 | 13 |
| Median time per attempt | 160 s | 149 s |
| Total time | 47 min | 41 min |

Eligible task indices 1, 2, 7, 15 and 17 passed both times. Indices 0, 10, 11, 16 and 19 failed both times. Indices 4, 9 and 18 passed only in the first repeat, and 5 and 6 only in the second.

**Gemma coding failures, 10 of 30.** Seven patches did not fix the problem: they left part of the behavior unfixed, raised a new error or broke other tests. Three runs hit the 30-turn limit. In all three, an early edit applied, then Gemma kept sending old text that no longer matched the file. In two of them it was mostly the text it had already replaced. File reads returned the updated file.

**pi and Patchsmith pipeline failures, 5 of 30.** pi ended without writing BRIEF.md, and the message it returned did not pass the frozen format checks (four cases) or ran into the output limit (one). Nothing was implemented. Even if all five had passed, neither repeat would have reached 12.

Patchsmith reported done 22 times. Six of those failed the hidden tests and one more failed the full suite.

The two changes most worth testing next are an edit error that says the text was already replaced by an earlier edit and shows the current lines, and one follow-up turn asking pi to write the brief when it has not. Neither addresses the seven wrong fixes.

[All 30 attempts](v2-results.json) with exit codes, refusal counts and hashes. Run `python check.py` to check the counts.

**Limits.** 15 historical tasks that were exposed in earlier work. The fixes were designed after seeing failures on two of them. One run, interrupted after 8 attempts and resumed, with no scored retries. No human acceptance review. No comparison with Qwen. The grep failures were left unfixed during the run, so their effect is unknown.

## Interruption and resume rule

The corrected Gemma-only run was interrupted after 8 of 30 attempts, when the driver and server ended with the agent session that had launched them. The cause is inferred from timing. Attempt 9 was cut off while pi was writing its brief and had no recorded outcome. It will run again from zero. The 8 finished rows are kept unchanged and are not rerun. The protocol and the practical rule are unchanged. Results are pending. A [resume record](v2-resume.json) with the row hashes was published before the first resumed attempt.

# Corrected Gemma repository run

## December 22, 2026 relaunch

A corrected Gemma-only pi and Patchsmith run has started from zero on the same 15 qualified tasks, two repeats each. Patchsmith now refuses writes outside the named files and needs a net edit there before it can finish. A complete brief returned as a message is accepted and labeled. Results are pending. The earlier stopped run stays on record. No Qwen run or default change. E80 stays stopped and E39 remains open.

The protocol was frozen before the first scored attempt. A [reduced record](v2-protocol.json) lists its hash and settings. The order, tasks, server settings, budgets, independent judge and practical rule match the first run. The setup must verify at least 12 of 15 tasks in each repeat with no applied change outside the named files. No scored retries and no attempts carried over.

What changed after the two failures below:

1. Brief delivery. A brief file created by pi is used as is. If pi created no file but its complete final message is a Markdown brief that meets the format and length checks and names every target file, the runner writes that text unchanged. Each attempt records which channel was used.
2. Edit scope. Patchsmith d421ba6 has an opt-in strict mode. It refuses native writes outside the exact listed files and does not finish on passing tests without a net edit in them. This revision has not been published. A refused write is reported separately from an applied change.
3. Tools. The unavailable find tool is no longer offered to pi. Its prompt says not to create a reproduction script and explains the message fallback.
4. Judging. A candidate that hangs an independent check past 300 seconds now counts as a failed attempt instead of stopping the run.

We replayed both original failures offline before launch. The missing Click brief was recovered and the Rich false success was refused. An excluded addition repair passed end to end. These checks do not measure repair quality.

The fixes were designed after seeing failures on two of these tasks, and all tasks were exposed in earlier work. This run cannot isolate the effect of any one change, compare Gemma with Qwen, show human acceptance or predict results on unseen tasks. The original stop record follows.

# Gemma repository pilot stopped on a false success

The Gemma-only pi and Patchsmith run stopped on a scope violation after two of 30 attempts. One brief was missing on disk. The other led to a reproduction script with no fix. Patchsmith reported success, but the upstream regression failed. The setup missed the practical gate. There is no model accuracy estimate. No Qwen run or default change. E80 stays stopped and E39 remains open.

## What failed

1. Click. The model returned a plan in its final message without writing BRIEF.md. The handoff failed, so Patchsmith never started on that task.
2. Rich. The 123-word brief identified the correct file and method and included a reproduction example. Patchsmith only added a separate reproduction script. It left the intended source byte-identical to the parent. The three visible tests passed twice and v5 automatically finished after five turns. The runner rejected the extra file in a disposable scoring copy and stopped as programmed. The implementation checkout remained clean.

A separate diagnostic on that scoring copy passed all three original tests, then failed the added isatty regression (one failure, three passes). The reference fix passed all four during qualification. The diagnostic did not change the rejection. No generated reproduction script was run as a command. No full candidate suite was needed after rejection.

The zero-violation criterion already failed. The remaining 28 attempts were never run and do not count as failures. This shows a handoff problem and a completion check that can accept irrelevant changes. It cannot identify a better model. The unavailable find dependency and restricted tool set also limit interpretation.

Before another run, validate that the brief exists, enforce editable paths before writing and require a relevant production change before automatic success. Keep the independent regression check. No fixes or retries were tested here.

[Reduced observations](attempts.json) omit private text, IDs, paths and timestamps. The added check in check.py verifies reported counts and gate logic only. The original launch record follows.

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
