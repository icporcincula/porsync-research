# Verification gate follow-ups: retry, missing briefs, real repositories

December 27, 2026. Exploratory. Follows [gate off vs on](../patchsmith-gate-off-on-2026-12-26/README.md).

- **Retry after a failed check: not worth turning on.** 43 retries on the synthetic tasks released 17 patches: 2 correct and 15 wrong. Six retries on real repositories released one patch, and it was wrong.
- **The 25 missing briefs were a word limit, not a model failure.** Every one was a complete brief that ran 2 to 85 words over 399. Telling the model its word count did not clearly help. Using the long briefs as written gave 1 correct patch in 25.
- **On 50 real bugs, the gate removed wrong patches and cost no correct ones.** Wrong patches fell from 18 to 11, correct ones stayed at 31. 11 of the 42 patches it let through were still wrong.

No default changed. Keep the gate on, recovery off and review every patch.

## Setup

Qwen4-35B-A3B on Basalt 0.7.0 (daily launcher), pi 1.9.0 briefs, installed Patchsmith 0.4.0-alpha.3.local2: v5, 30 turns, 30,000-token budget. The [protocol](protocol.md), schedule and analysis were frozen before any scored run. All 799 scheduled units finished: 430 for the retry, 169 for briefs and 200 for real repositories (50 briefs, 150 attempts). Hidden tests were opened only after all inference, with the server stopped.

## 1. Retry after a failed check

Each of the 215 usable briefs from the earlier study ran twice, once with recovery off and once with it on. These tasks were already used, so this is a follow-up and not a fresh test. On a failed check the model saw the test name and error message once, then continued with its remaining turns.

| | Recovery off | Recovery on |
|---|---|---|
| Runs | 215 | 215 |
| Handed over as done | 173 | 189 |
| Correct | 48 | 55 |
| Wrong | 125 | 134 |
| Withheld by the check | 40 | 26 |
| Mean Patchsmith seconds | 11.2 | 12.3 |

| On minus off, averaged equally across tasks | Mean | 95% interval |
|---|---|---|
| Correct | +0.029 | -0.010 to +0.068 |
| Wrong | +0.053 | +0.000 to +0.112 |

The frozen label is `more_wrong_only`. The lower bound for wrong patches is 0.0004, so that is barely above zero.

The retries themselves give the clearer answer, because the patch at the first failed check was saved:

| 43 retries, on 17 tasks | |
|---|---|
| Edited the code after the feedback | 40 |
| Released, correct | 2 |
| Released, wrong | 15 |
| Still withheld | 26 |
| Already correct before the retry | 0 |

So 12% of patches released by a retry were correct, against 31% of patches that passed first time in the same arm (53 of 172). The other 5 extra correct patches in the recovery arm came from runs with no retry, which is run-to-run variation. A run with a retry took 17.0 seconds against 11.2.

The likely reason is that the feedback names one symptom. The model fixes that symptom, the check goes green, and the rest of the bug remains. After the retry the check is also no longer independent.

## 2. The 25 runs without a brief

The counts reconcile: 13 with the gate off and 12 with it on, across 16 tasks. All 25 failed the same way.

| Brief drafts in the 240 earlier runs | |
|---|---|
| First draft within the limit | 88 |
| First draft too long, second accepted | 127 |
| Both drafts too long | 25 |

The second drafts had 401 to 484 words, 21 of them no more than 30 over. None was cut off and there were no model or server errors. The rejection message states the limit but not the length of the draft.

**Remedy tested:** tell the model its word count and ask for about 300 words.

| | Current message | With word count |
|---|---|---|
| Usable brief, 16 affected tasks | 45 of 48 | 47 of 48 |
| Usable brief, 24 other tasks | 24 of 24 | 24 of 24 |
| Correct patches, all 40 tasks | 10 of 72 | 8 of 72 |

The difference on affected tasks is +0.042 (-0.042 to +0.125), so the remedy is not shown to work. The current message failed 25 of 96 times on these tasks before and 3 of 48 times now. They were picked for failing, so some improvement was expected with no change at all, and it left little to fix.

**Long drafts used as written:** of the 25, Patchsmith returned 21 patches, 1 correct and 20 wrong, and withheld 4. The limit cost about one correct patch.

If the missing briefs are a nuisance, accepting a second draft of up to 500 words would have kept all 25 without another model call. It would not noticeably raise correct patches.

## 3. Real repositories

50 merged bug fixes from 18 public Python repositories, from the [benchmark frozen on December 26](../trusted-recovery-preparation-2026-12-26/README.md). No model had run on them here. Before the freeze, all 50 were rechecked: visible tests pass on the original code, the reproducer and the withheld upstream tests both fail on it, and all pass with the upstream fix. No case was excluded in this run.

Each case used one brief for all three modes. Correct means the withheld upstream tests pass.

| | Gate off | Gate on | Gate on + retry |
|---|---|---|---|
| Cases | 50 | 50 | 50 |
| Handed over as done | 49 | 42 | 42 |
| Correct | 31 | 31 | 31 |
| Wrong | 18 | 11 | 11 |
| Share of handed-over patches that were correct | 63% | 74% | 74% |
| Mean Patchsmith seconds | 24.4 | 34.8 | 39.5 |

| Difference per case | Wrong | Correct |
|---|---|---|
| Gate on minus off | -0.14 (-0.24 to -0.04) | 0 |
| Retry minus gate on | 0 (-0.06 to +0.05) | 0 (-0.09 to +0.07) |

- The gate withheld 7 patches and none was correct. Applied afterwards to the gate-off patches, the check would have blocked 8 of 18 wrong ones and none of the 31 correct ones.
- 6 retries: 0 correct, 1 wrong, 5 still withheld. That is too few to judge the retry on real code alone, but it points the same way as part 1.
- Two cases went from wrong to correct and two from correct to withheld between the gate and retry modes. None of the retries produced a correct patch, so those gains are variation.

## Which bugs remained unsolved?

A post hoc comparison by case found that all three modes handed over wrong patches for the same nine bugs. With retries enabled, two other wrong answers became correct, two correct answers were withheld and two previously withheld answers were wrong. This explains why the totals stayed the same. None of the six actual retries produced a correct patch.

**Later the same day:** two of these nine labels look doubtful, because the withheld tests want details the issue never states. The counts above are unchanged. See [the adjacent-check study](../patchsmith-adjacent-check-2026-12-27/README.md).

The next test should compare a single reproducer with one that also checks an adjacent edge case. Write both checks from the issue description before seeing a reference fix. Use fresh bugs for scoring and reserve these nine for diagnosis.

## Limits

- One model, one machine. Temperature 0 did not make Patchsmith runs repeatable: only 15 of 215 matched pairs gave the same accepted patch.
- An AI agent that knew the fixes wrote the checks and reproducers. That favors the gate, and nobody else has reviewed them.
- Real-repository runs were given the names of the files to change, as the daily workflow requires. That makes them easier than working from the issue alone. Those fixes are public, and whether Qwen4 saw them in training is unknown.
- Real-repository runs changed four things from the benchmark's own protocol, all decided before results: the installed Patchsmith build and daily settings, the file list, shorter check feedback, and an 1,800-second limit because Docker checks count toward it. One brief stayed over the word limit and was used as written.
- These 50 cases are no longer unseen for this model.
- No correction was made for several comparisons. No person reviewed the patches.

## Interruptions

- Two real-repository attempts hit a server HTTP 500 while free memory was low. Both were kept and rerun once, as the protocol allows. Neither failed again.
- At 20:36 a routine restart found port 8096 in use, and at 20:47 the server exited while loading. Both happened between cases. No attempt was lost. Two small wrappers (`supervise.py`, `nudge.py`) were added after the freeze to restart the driver or the server. The frozen driver did not change.
- Docker dropped a line of test output twice. The checker noticed and reran both.

## Files

[results.json](results.json) has all 799 rows with statuses, times, counts and hashes. `analysis-a.json` (retry), `analysis-b.json` (briefs) and `analysis-c.json` (real repositories) are the frozen outputs. [missing-briefs.json](missing-briefs.json) has the word counts for the 25 missing briefs. Run `python -B check.py` to rebuild all three analyses from the rows.

Scoring was run twice with identical results. Task, case and repository numbers are opaque. One local file path in [analyze.py](analyze.py) was replaced; [analyze_real_repos.py](analyze_real_repos.py) is the benchmark's own analysis, unchanged. Task text, case identities, tests, reproducers, briefs, patches, feedback text, logs and the runner are withheld. The released files support the arithmetic, not a rerun or a rescoring.

E39 follow-ups are unchanged.
