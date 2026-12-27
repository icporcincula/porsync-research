# Does Patchsmith's verification gate cut wrong patches?

December 26, 2026. Exploratory.

With the gate on, wrong patches handed over as done fell from 81 to 61 of 120 runs, and correct patches went from 24 to 29. Under the frozen rule this counts as fewer false acceptances without material loss. The gate is a filter, not a fix: 61 of the 90 patches it let through were still wrong. The reduction was not shown on the 24 tasks without a previously used topic.

## Setup

Qwen4-35B-A3B on Basalt 0.7.0 writes a brief in pi, then implements it with Patchsmith v5 (30 turns, 30,000-token budget). 40 synthetic multi-file Python tasks, 3 repeats, 2 arms, 240 runs. Every run writes its own brief.

- **Gate off:** the visible test suite must pass.
- **Gate on:** a check written by the task author must also fail on the original code and pass on the final patch.

A failed check withholds the patch. The model is never told and gets no second try. A patch is correct if it applies, changes only the named files and passes the visible and hidden tests. The [protocol](protocol.md) was frozen before the first run.

## Results

| | Gate off | Gate on |
|---|---|---|
| Runs | 120 | 120 |
| Handed over as done | 105 | 90 |
| Correct | 24 | 29 |
| Wrong | 81 | 61 |
| Share of handed-over patches that were correct | 23% | 32% |
| Withheld by the gate | - | 18 |
| No usable brief | 13 | 12 |
| Turn limit | 2 | 0 |
| Mean seconds per run | 25.9 | 27.7 |
| Correct by repeat | 9, 8, 7 | 11, 10, 8 |
| Wrong by repeat | 27, 28, 26 | 20, 19, 22 |

| On minus off, per run | Mean | 95% interval |
|---|---|---|
| Wrong patches handed over | -0.167 | -0.300 to -0.042 |
| Correct patches | +0.042 | -0.033 to +0.125 |
| Wrong, 24 tasks without a prior topic | -0.083 | -0.250 to +0.069 |
| Correct, 24 tasks without a prior topic | +0.028 | -0.069 to +0.125 |

Intervals are a percentile bootstrap over tasks. The gate cannot improve a patch, so the 5 extra correct patches are run-to-run variation.

**Same patches, gate applied afterwards.** Running the check on every patch from the gate-off arm removes that variation. It would have withheld 22 of the 81 wrong patches and none of the 24 correct ones.

**Why patches were wrong.** Every wrong patch passed the visible suite. All 81 with the gate off and 60 of 61 with it on failed the hidden tests. The remaining one hit the judge time limit, which counts as not correct.

## Limits

- One author wrote the tasks and the checks, knowing the defects. That favors the gate.
- Invented small packages, one model, one machine. Repeats at temperature 0 are not independent, so tasks are the unit of inference.
- 27 of 40 tasks with the gate off and 24 with it on were never solved, so the counts of correct patches are small.
- The check covers one reported symptom. The hidden tests cover more, so a pass is not proof of a full fix.
- No person reviewed the patches.

## Interruption

The run was paused after 12 runs on December 23 to free the GPU and resumed on December 26 with every pinned file unchanged. The thirteenth run had been cut off with no recorded outcome. It was kept aside and started again from zero. There were no infrastructure reruns. An unrelated CPU job was running when the second session started, which may have affected timings slightly.

## Files

[results.json](results.json) has all 240 runs with statuses, times, counts and hashes. [analysis.json](analysis.json) is the output of the frozen [analyze.py](analyze.py). Run `python -B check.py` to rebuild that output from the rows.

Judging was run twice with identical results. Task numbers are opaque. Task text, tests, checks, briefs, patches, logs and the runner are withheld because the tasks are a sealed holdout. The released files support the arithmetic, not a rerun or a rescoring.
