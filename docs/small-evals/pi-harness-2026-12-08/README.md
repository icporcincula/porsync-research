# pi harness studies: which harness writes the brief, which implements

Prepared 2026-12-08. **Four runs, one repeat each; descriptive limits.** Unnumbered private studies on the local coding baseline (Qwen4-35B-A3B on Basalt v0.7.0, NVFP4), following the [E68 package](../e68-2026-12-08/README.md). This package is separate from the unrun E68 Buun research lead.

The E68 baseline had a model write a brief, then implement it. These studies ask which harness should write the brief (pi 0.73.1 or opencode) and whether pi could replace Patchsmith v5 as the implementer. pi writes briefs with about 3 to 5 times fewer tokens and in about 2 to 2.7 times less wall-clock than opencode with task success level overall (the three comparisons gave +0.094, -0.188 and +0.062 for pi minus opencode, all with intervals reaching zero). As the implementer pi tied Patchsmith v5 (26/32 each) but was about 2.6x slower. Read [results.md](results.md) and the four frozen configurations (`*/plan.json`).

## Offline verification

From this package directory, Python 3 standard library only:

```sh
python -B scripts/analyze.py
python -B verify.py
```

`analyze.py` recomputes all four paired bootstrap analyses (10,000 resamples; seeds 6608, 6609, 7102, 7102) from the reduced rows and brief-step records and requires them to equal the saved `analysis.json`. `verify.py` checks package hashes, row counts and success counts without writing anything. The brief rule (non-inferior if the lower 95% bound of pi minus comparison exceeds -0.15; lighter if median tokens and median wall-clock are both at least 25% lower with an interval below 1) was frozen before each run.

## Selection and reproduction boundary

[PROVENANCE.json](PROVENANCE.json) records original SHA-256 values and transformations; [FILES.json](FILES.json) records released bytes. Rows keep task IDs, arm labels, saved success labels, order, counters and numeric timing and usage. Attempt IDs, free-text notes, changed file names, hidden-test output, violation details and timestamps are omitted; absolute paths in plans are generalized. Brief-step records keep length, tool, request and token counts; the brief texts, error text and file names are withheld as model outputs on private tasks. Task prompts, the fresh task authoring code, sealed fixtures, hidden tests, reference and wrong solutions, generated patches, transcripts and raw logs are excluded; so are the two unscored dry runs. The 16 fresh tasks were authored for these studies and remain private so they stay unseen. No claim is made that labels can be independently rescored or that inference can be reproduced from this package. No third-party redistribution rights or endorsement are implied.

Credits: Qwen team (Qwen4-35B-A3B); Basalt v0.7.0 by jesdga95; pi (`@mariozechner/pi-coding-agent`) and its author; opencode; Patchsmith v5 is the operator's own harness. No model, GPU, API or server action was used for this preparation. Earlier E39 follow-ups remain unresolved.
