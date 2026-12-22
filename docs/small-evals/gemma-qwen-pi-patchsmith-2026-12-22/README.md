# Gemma vs Qwen in pi + Patchsmith

December 22, 2026.

Gemma 4 26B verified 19 of 30 attempts and Qwen4 35B 21 of 30 in pi + Patchsmith on 15 previously used repository tasks, two repeats each. A 2-task lead is under the frozen 4-task margin, so the models count as level on quality and the frozen rule picks Qwen on time: 97 against 244 seconds of attempt time per verified task. Neither model reached 12 of 15 in either repeat. The fixes were chosen after reading Gemma failures on these tasks. No default has been changed.

## Rule, frozen before the run

- **Question:** Which model should be the default for pi + Patchsmith?
- **Primary:** Verified tasks out of 30 per model (15 tasks, 2 repeats): visible, hidden and full tests all pass on a fresh checkout and only named files change.
- **Clear winner:** A model is the default if it leads by at least 4 of 30 and is not behind in either repeat.
- **Otherwise:** The models count as level on quality, and the one with less total attempt time per verified task is the default.
- **Also reported:** Whether each model reaches the earlier bar of 12 of 15 in each repeat.
- **Failures:** Timeouts, missing briefs, Patchsmith errors, unapplicable patches and out-of-scope changes count as failures. No scored retries.
- **Infrastructure:** An attempt with no row (process killed, server or harness exception) is moved to interrupted/ and run again from zero. Two harness exceptions on one attempt stop the run for review.
- **Known bias:** The 15 tasks were used before, and the three fixes were chosen after reading Gemma failures on them.

**Outcome.** Qwen led by 2 tasks. That is not a clear win, so the rule's time tiebreak applies and names Qwen. The 12 of 15 bar was missed in all four model-repeat blocks.

## Setup

pi writes a brief, Patchsmith v5 implements it (30 turns, 30,000-token context budget), and a fresh checkout is judged by visible, hidden and full tests. Both models ran on Basalt 0.9.0 with 40,960 context, one slot and no drafting. Qwen ran at low reasoning effort, its daily baseline. Model-specific engine settings are in [protocol.json](protocol.json). Blocks ran in the order Gemma, Qwen, Qwen, Gemma.

Three changes since the [earlier Gemma-only run](../gemma-pi-patchsmith-2026-12-22/README.md): a failed edit now says the text was already replaced and shows current lines, pi gets one follow-up turn when it has no usable brief, and ripgrep is available to pi.

## Results

| | Gemma r1 | Gemma r2 | Gemma total | Qwen r1 | Qwen r2 | Qwen total |
|---|---|---|---|---|---|---|
| Verified | 11/15 | 8/15 | 19/30 | 10/15 | 11/15 | 21/30 |
| Wrong fix | 2 | 4 | 6 | 4 | 3 | 7 |
| Turn limit (30) | 1 | 1 | 2 | 1 | 0 | 1 |
| Stopped: repeated calls | 0 | 1 | 1 | 0 | 1 | 1 |
| Stopped: context budget | 0 | 1 | 1 | 0 | 0 | 0 |
| Stopped: tests failed | 1 | 0 | 1 | 0 | 0 | 0 |
| No usable brief | 0 | 0 | 0 | 0 | 0 | 0 |
| Out-of-scope applied changes | 0 | 0 | 0 | 0 | 0 | 0 |
| Said done | 13 | 12 | 25 | 14 | 14 | 28 |
| Said done, checks failed | 2 | 4 | 6 | 4 | 3 | 7 |
| pi follow-up turns (verified after) | 2 (2) | 0 (0) | 2 (2) | 3 (1) | 1 (1) | 4 (2) |
| Failed edit calls | 17 | 22 | 39 | 5 | 0 | 5 |
| of which: text already replaced | 8 | 15 | 23 | 0 | 0 | 0 |
| Refused writes outside named files | 6 | 12 | 18 | 0 | 0 | 0 |
| Refused writes to test files | 2 | 5 | 7 | 0 | 0 | 0 |
| pi grep errors | 0 | 0 | 0 | 2 | 4 | 6 |
| Patchsmith grep errors | 0 | 1 | 1 | 0 | 0 | 0 |
| Median seconds per attempt | 123 | 138 | 134 | 53 | 52 | 52 |
| Mean seconds per attempt | 151 | 158 | 155 | 65 | 70 | 68 |
| Attempt seconds per verified task | 206 | 296 | 244 | 98 | 96 | 97 |
| Total attempt minutes | 38 | 40 | 77 | 16 | 18 | 34 |

Time is per attempt and excludes server start. All 60 attempts produced a usable brief. Gemma's five message-delivered briefs passed the format checks. Both Gemma follow-ups were for a missing brief. All four Qwen follow-ups were for a brief of 400 words or more. Five of Qwen's six pi grep errors were the read guard refusing a path, and one was an invalid regular expression. None was the earlier missing ripgrep.

## Per task

| Task index | Repo | Gemma r1 | Gemma r2 | Qwen r1 | Qwen r2 | Flips between repeats |
|---|---|---|---|---|---|---|
| 0 | click | pass | wrong fix | wrong fix | wrong fix | Gemma |
| 1 | rich | pass | pass | pass | pass | - |
| 2 | marshmallow | pass | pass | pass | pass | - |
| 4 | rich | pass | pass | pass | pass | - |
| 5 | rich | pass | turn limit | turn limit | pass | Gemma, Qwen |
| 6 | rich | pass | wrong fix | pass | pass | Gemma |
| 7 | rich | pass | pass | pass | pass | - |
| 9 | click | wrong fix | wrong fix | pass | pass | - |
| 10 | click | wrong fix | wrong fix | wrong fix | wrong fix | - |
| 11 | rich | tests failed | loop | pass | pass | - |
| 15 | marshmallow | pass | pass | pass | pass | - |
| 16 | click | turn limit | context | wrong fix | loop | - |
| 17 | click | pass | pass | pass | pass | - |
| 18 | click | pass | pass | wrong fix | wrong fix | - |
| 19 | click | pass | pass | pass | pass | - |

Seven tasks passed all four times (indices 1, 2, 4, 7, 15, 17 and 19). Indices 10 and 16 failed all four times. Gemma changed pass/fail between repeats on three tasks, Qwen on one.

## Against the earlier Gemma run

Gemma verified 8 and 7 in the earlier run and 11 and 8 here. Unusable briefs went from 5 to 0, wrong fixes from 7 to 6, and runs that ended without a patch for other reasons from 3 to 5. This is a description only: three things changed at once on tasks already seen, so it does not show what any one fix did.

## Limits

- 15 historical tasks, exposed in earlier work. The three fixes were chosen after reading Gemma failures on them, which may favor Gemma.
- One run, two repeats. A 2-task difference is within what repeats of the same model showed (Gemma moved by 3).
- No human acceptance review of patches.
- One machine, one quantization and one reasoning setting per model.
- The Patchsmith revision used is not published. Raw logs, patches and upstream code are not released.
- No scored attempt was interrupted or retried.

## Files

[results.json](results.json) has all 60 attempts with exit codes, counts and hashes. [protocol.json](protocol.json) has the frozen rule and settings. [scripts/](scripts/) has the runner; one path in `fixture.py` is redacted, and both hashes are listed. Run `python check.py` to check the counts and the rule. The scripts depend on local model weights and task snapshots, so they do not reproduce the run by themselves.
