# Does a pi brief help more when the tasks are harder? Two development evals, t74x and t75x

Prepared 2026-12-12. **Two runs, each 60 tasks x 3 repeats x 2 arms (360 attempts per pool); descriptive limits, no claim rule.** Unnumbered private development evals on the local coding baseline (Qwen4-35B-A3B on Basalt v0.7.0, NVFP4, implementer Patchsmith v5 with 30 turns and a 30,000-token input budget). They follow [the larger-pool brief-writer study](../brief-writer-larger-pool-2026-12-10/README.md), which found a brief lifted success but could not separate two brief writers.

Arm N gets no brief; arm P gets a `BRIEF.md` written per attempt by pi 1.9.0 running the same local Qwen4. Result: **on t74x, a pool that proved easy (63% without a brief), the brief lifted success by +0.089 (95% interval -0.006 to +0.183, 113 vs 129 of 180). On t75x, a harder pool (33% without a brief), it lifted success by +0.144 (+0.061 to +0.228, 60 vs 86 of 180), with the lift concentrated on the hard tier (+0.175, +0.079 to +0.278) and a mid-tier lift indistinguishable from zero (+0.074, -0.093 to +0.241).** The two overall intervals overlap. Read [results.md](results.md) and the two plans, [plan-t74x.json](plan-t74x.json) and [plan-t75x.json](plan-t75x.json).

This is a development signal only: two pools, one author each (astra, a GPT model), no pre-set threshold, one model on one machine.

## Offline verification

From this package directory, Python 3 standard library only:

```sh
python -B scripts/analyze.py
python -B verify.py
```

`analyze.py` recomputes the paired task-clustered bootstrap (10,000 resamples, seed 7302) from the reduced rows and requires it to equal the saved `analysis.json`; the values also equal the private runs' analyses. `verify.py` checks package hashes, row counts and success counts without writing anything.

## Selection and reproduction boundary

[PROVENANCE.json](PROVENANCE.json) records original SHA-256 values and transformations; [FILES.json](FILES.json) records released bytes. Rows keep task ID, family, language, tier, arm, repeat, order position, saved success label, failure code, status and reason codes, and numeric timing, token, request and resource counters. Attempt IDs, free-text notes, changed file names, hidden-test output, violation details, tool-call counts and timestamps are omitted; the absolute pi path in each plan is removed. Task prompts, task authoring code, sealed fixtures, hidden tests, reference solutions, briefs, generated patches, transcripts, raw logs and the unscored calibration runs stay private, so the pools remain unseen and reusable. No claim is made that labels can be independently rescored or that inference can be reproduced from this package. No third-party redistribution rights or endorsement are implied.

Credits: Qwen team (Qwen4-35B-A3B); Basalt v0.7.0 by jesdga95; pi and its author; Patchsmith v5 is the operator's own harness; the task pools were written by a GPT model. No model, GPU, API or server action was used for this preparation. Earlier E39 follow-ups remain unresolved.
