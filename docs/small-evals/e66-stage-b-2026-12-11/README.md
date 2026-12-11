# E66: Microsoft FreeHand versus Patchsmith v5 on two local models (complete)

Prepared 2026-12-11. **One run, 32 tasks x 2 repeats x 2 harnesses x 2 models (256 attempts), all recorded; descriptive limits.** This completes the study whose stopped state is recorded in [the 2026-12-08 package](../e66-2026-12-08/README.md); that package stays as the historical record.

Result: **FreeHand is non-inferior to Patchsmith v5 on success on both models and numerically ahead** (Inkling 2 Mini 45 vs 35 of 64, difference +0.156, interval 0.000 to +0.313; Ternary Bonsai 2.5 27B 46 vs 13 of 64, +0.516, +0.344 to +0.672), **but slower per success** (throughput ratio 0.70 and 0.19), so the frozen efficiency rule is not met and the label is `inconclusive` for both models. Patchsmith v5 on Bonsai mostly stopped early. Read [results.md](results.md) and the [freeze record with amendments](stage-b-freeze-record.md).

## Offline verification

From this package directory, Python 3 standard library only:

```sh
python -B verify.py
```

`verify.py` checks package hashes, row counts and success counts, then runs the frozen analyzer ([scripts/e66_analyze.py](scripts/e66_analyze.py), unchanged) on the reduced rows and requires the output to equal the saved [analysis.json](analysis.json). It never calls a model or scorer and writes nothing.

## Selection and reproduction boundary

[PROVENANCE.json](PROVENANCE.json) records original SHA-256 values and transformations; [FILES.json](FILES.json) records released bytes. Rows keep model, harness, task slug, family, language, repeat, order position, saved success label, timing, token and request counters, and status flags. Per-attempt tails, violation details, hidden-test output, changed files, generated patches, transcripts, raw logs, task prompts, fixtures, hidden tests and reference solutions are excluded. No claim is made that labels can be independently rescored or that inference can be reproduced from this package. The 128 base-harness Patchsmith rows from the earlier run are not released as outcomes. No third-party redistribution rights or endorsement are implied.

Credits: Microsoft FreeHand (pinned commit in the freeze record); Inkling 2 Mini; Ternary Bonsai 2.5 27B (PrismML); llama.cpp and the PrismML llama.cpp build; Patchsmith v5 is the operator's own harness. No model, GPU, API or server action was used to prepare this package beyond the original run.
