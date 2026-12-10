# Harness input budget on coding-agent work: how much context does the implementer need

Prepared 2026-12-11. **One run, 72 tasks x 2 repeats x 4 arms (576 attempts); descriptive limits.** Unnumbered private study on the local coding baseline (Qwen4-35B-A3B on Basalt v0.7.0, NVFP4). It follows [the speculative decoding study](../spec-decoding-2026-12-10/README.md), whose frozen pi briefs and 72 tasks it reuses.

Patchsmith v5 runs with a 30,000-token input budget. This study varies only that budget (8,000, 16,000, 30,000 and 60,000 tokens; arms B8, B16, B30, B60) on the same weights, the same server (131,072-token context for every arm), the same frozen briefs and the same tasks. Result: **all four arms were level (73, 72, 70 and 72 of 144 verified passes; each arm minus B30 between -0.014 and +0.049 at the interval ends), with no time saving (median 8.4 to 8.5 s per attempt) and no context-budget stop at any budget.** B8 and B16 are non-inferior to B30; B60 is not shown superior; no change to the default is recommended. The budget rarely binds on these short tasks (median peak prompt about 5,000 tokens), so B16, B30 and B60 behave identically in practice and only B8 compacted (70 of 144 attempts). Read [results.md](results.md) and the frozen configuration [plan.json](plan.json).

## Offline verification

From this package directory, Python 3 standard library only:

```sh
python -B scripts/analyze.py
python -B verify.py
```

`analyze.py` recomputes the paired task-clustered bootstrap (10,000 resamples, seed 7602) from the reduced rows and requires it to equal the saved `analysis.json`. `verify.py` checks package hashes, row counts and success counts without writing anything.

## Selection and reproduction boundary

[PROVENANCE.json](PROVENANCE.json) records original SHA-256 values and transformations; [FILES.json](FILES.json) records released bytes. Rows keep task IDs, arm label, repeat, order position, saved success label, failure code and a status/reason code, numeric timing, token, request, compaction and resource counters. Attempt IDs, free-text notes, changed file names, hidden-test output, violation details, tool-call counts and timestamps are omitted; the absolute pi path in the plan is removed. Task prompts, task authoring code, sealed fixtures, hidden tests, reference solutions, briefs, generated patches, transcripts and raw logs are excluded; the plan carries only hashes of the briefs. The 72 tasks remain private so they stay unseen. No claim is made that labels can be independently rescored or that inference can be reproduced from this package. No third-party redistribution rights or endorsement are implied.

Credits: Qwen team (Qwen4-35B-A3B); Basalt v0.7.0 by jesdga95; pi and its author; Patchsmith v5 is the operator's own harness. No model, GPU, API or server action was used for this preparation. Earlier E39 follow-ups remain unresolved.
