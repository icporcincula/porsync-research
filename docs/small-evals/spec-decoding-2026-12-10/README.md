# Speculative decoding on coding-agent work: does drafting speed up verified completions

Prepared 2026-12-10. **One run, 72 tasks x 2 repeats x 2 arms (288 attempts); descriptive limits.** Unnumbered private study on the local coding baseline (Qwen4-35B-A3B on Basalt v0.7.0, NVFP4). It follows [the brief writer on a larger pool study](../brief-writer-larger-pool-2026-12-10/README.md), whose pi briefs and 72 tasks it reuses.

Basalt drafts tokens by default (MTP drafter, window 8). This study compares that default (arm S) with `--spec 0`, plain decoding (arm Z), on the same weights, the same frozen briefs and the same implementer (Patchsmith v5), one request at a time. Result: **drafting gave 1.29 times the verified passes per task-hour (95% interval 1.17 to 1.42) and 1.10 times per operational hour including server startup (1.03 to 1.18), with identical success (72/144 in both arms; S minus Z 0.000, interval -0.028 to +0.028, non-inferior).** Read [results.md](results.md) and the frozen configuration [plan.json](plan.json).

## Offline verification

From this package directory, Python 3 standard library only:

```sh
python -B scripts/analyze.py
python -B verify.py
```

`analyze.py` recomputes the paired task-clustered bootstrap (10,000 resamples, seed 7402) from the reduced rows and phase timings and requires it to equal the saved `analysis.json`. `verify.py` checks package hashes, row counts and success counts without writing anything.

## Selection and reproduction boundary

[PROVENANCE.json](PROVENANCE.json) records original SHA-256 values and transformations; [FILES.json](FILES.json) records released bytes. Rows keep task IDs, arm label, repeat, order position, saved success label and failure code, and numeric timing, token, request and resource counters. Attempt IDs, free-text notes, changed file names, hidden-test output, violation details and timestamps are omitted; the absolute pi path in the plan is removed. Task prompts, task authoring code, sealed fixtures, hidden tests, reference solutions, briefs, generated patches, transcripts and raw logs are excluded; the plan carries only hashes of the briefs. The 72 tasks remain private so they stay unseen. No claim is made that labels can be independently rescored or that inference can be reproduced from this package. No third-party redistribution rights or endorsement are implied.

Credits: Qwen team (Qwen4-35B-A3B); Basalt v0.7.0 by jesdga95; pi and its author; Patchsmith v5 is the operator's own harness. No model, GPU, API or server action was used for this preparation. Earlier E39 follow-ups remain unresolved.
