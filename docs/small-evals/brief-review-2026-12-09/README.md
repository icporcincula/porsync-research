# Brief quality and REVISE path: which harness writes the better brief, and does a review step help

Prepared 2026-12-09. **One run, 48 fresh tasks, 3 repeats; descriptive limits.** Unnumbered private study on the local coding baseline (Qwen4-35B-A3B on Basalt v0.7.0, NVFP4), following the [pi harness studies](../pi-harness-2026-12-08/README.md). This package is separate from the unrun E68 Buun research lead.

The earlier studies found pi writes the brief in about a third of opencode's time with quality that flipped between small runs. This study asks it again on 48 new tasks with 3 repeats, and tests a reviewer that can send a brief back once. Result: **a brief matters (+0.26 pi, +0.33 opencode over no brief), opencode's brief was better than pi's by 0.069 (interval -0.139 to -0.007, marginal), and the reviewer was not shown to help (+0.028, interval -0.007 to +0.069).** pi used about 0.15 of opencode's tokens and 0.37 of its wall-clock per brief. Read [results.md](results.md) and the frozen configuration [plan.json](plan.json).

## Offline verification

From this package directory, Python 3 standard library only:

```sh
python -B scripts/analyze.py
python -B verify.py
```

`analyze.py` recomputes the paired bootstrap contrasts (10,000 resamples, seed 7202), the reviewer statistics and the weight medians from the reduced rows, brief steps and review steps, and requires them to equal the saved `analysis.json`. `verify.py` checks package hashes, row counts and success counts without writing anything.

## Selection and reproduction boundary

[PROVENANCE.json](PROVENANCE.json) records original SHA-256 values and transformations; [FILES.json](FILES.json) records released bytes. Rows keep task IDs, arm labels, saved success labels, order, counters and numeric timing and usage. Attempt IDs, free-text notes, changed file names, hidden-test output, violation details and timestamps are omitted; the absolute pi path in the plan is removed. Brief-step and review-step records keep length, tool, request, token and verdict fields; the brief texts, reviewer notes and prompt, error text and file names are withheld as model outputs on private tasks. Task prompts, the task authoring code, sealed fixtures, hidden tests, reference and wrong solutions, generated patches, transcripts and raw logs are excluded, as are the unscored dev calibration and the interrupted and voided records other than the two voided rows in `rows-voided-A3.jsonl`. The 48 tasks were authored for this study and remain private so they stay unseen. No claim is made that labels can be independently rescored or that inference can be reproduced from this package. No third-party redistribution rights or endorsement are implied.

Credits: Qwen team (Qwen4-35B-A3B); Basalt v0.7.0 by jesdga95; pi (`@mariozechner/pi-coding-agent`) and its author; opencode; Patchsmith v5 is the operator's own harness. No model, GPU, API or server action was used for this preparation. Earlier E39 follow-ups remain unresolved.
