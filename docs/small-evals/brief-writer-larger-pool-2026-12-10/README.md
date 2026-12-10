# Brief writer on a larger, mixed-difficulty pool: does pi or opencode write the better brief

Prepared 2026-12-10. **One run, 72 fresh tasks, 3 repeats; descriptive limits.** Unnumbered private study on the local coding baseline (Qwen4-35B-A3B on Basalt v0.7.0, NVFP4), following [the brief quality and REVISE study](../brief-review-2026-12-09/README.md). This package is separate from the unrun E68 Buun research lead.

That study found opencode's brief ahead of pi's by 0.069 (marginal), with the gap sitting in the easier tasks. This one asks again on 72 new tasks with a wider difficulty spread, three repeats and a fixed pre-registered decision rule, with no review step. Result: **both briefs lift success over no brief (+0.130 pi, +0.102 opencode), and the pi brief was non-inferior to the opencode brief (pi minus opencode +0.028, interval -0.065 to +0.120; neither writer shown ahead).** The earlier opencode lead was not reproduced. pi used about 0.20 of opencode's tokens and 0.40 of its wall-clock per brief. Read [results.md](results.md) and the frozen configuration [plan.json](plan.json).

## Offline verification

From this package directory, Python 3 standard library only:

```sh
python -B scripts/analyze.py
python -B verify.py
```

`analyze.py` recomputes the paired bootstrap contrasts (10,000 resamples, seed 7302), the tier splits and the weight medians from the reduced rows and brief steps, and requires them to equal the saved `analysis.json`. `verify.py` checks package hashes, row counts, success counts and the failure-sorting accounting without writing anything.

## Selection and reproduction boundary

[PROVENANCE.json](PROVENANCE.json) records original SHA-256 values and transformations; [FILES.json](FILES.json) records released bytes. Rows keep task IDs, arm labels, the author's tier label, saved success labels, order, counters and numeric timing and usage. Attempt IDs, free-text notes, changed file names, hidden-test output, violation details and timestamps are omitted; the absolute pi path in the plan is removed. Brief-step records keep length, tool, request, token and validity fields; the brief texts, error text and file names are withheld as model outputs on private tasks. The failure-sorting file keeps only a category per failed attempt. Task prompts, the task authoring code, sealed fixtures, hidden tests, reference and wrong solutions, generated patches, transcripts and raw logs are excluded, as are the unscored dev calibration tasks and their results. The 72 tasks were authored for this study and remain private so they stay unseen. No claim is made that labels can be independently rescored or that inference can be reproduced from this package. No third-party redistribution rights or endorsement are implied.

Credits: Qwen team (Qwen4-35B-A3B); Basalt v0.7.0 by jesdga95; pi (`@mariozechner/pi-coding-agent`) and its author; opencode; Patchsmith v5 is the operator's own harness. No model, GPU, API or server action was used for this preparation. Earlier E39 follow-ups remain unresolved.