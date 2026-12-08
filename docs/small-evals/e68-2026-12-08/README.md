# E68: a Qwen4-written brief for two coding implementers

Prepared 2026-12-08. **One repeat, 32 tasks; descriptive limits.** This package concerns the completed coding-brief study, not the unrelated, unrun E68 Buun research lead.

A local model's own brief lifted two coding models; the brief did the work. Bonsai 2.5 passed 19/32 tasks alone, 15/32 with a fixed template, and 25/32 with the Qwen4-written brief. Qwen4-35B-A3B passed 14/32 alone and 26/32 with the frozen brief. All 32 visible-test reviews said PASS, including seven hidden-test failures: B final equals B1 and the revision path never ran. The implementer comparison with the same brief is inconclusive, not an equivalence result.

Read [results.md](results.md), both frozen configurations ([Phase 2](phase2/plan.json), [Phase 3](phase3/plan.json)), and the full-precision [combined analysis](phase3/analysis.json). Earlier drafts proposed other backends and clients; the frozen plans and completed-run record govern this release. Phase 2 includes three server-error rows (A one, C two), retained as failures. Cross-phase contrasts are descriptive. One machine, 32 tasks, ceiling effects, different samplers and unconfirmed per-request reasoning effort limit generalization.

## Offline verification

From this package directory, Python 3 standard library only:

```sh
python -B scripts/e68_analyze.py phase2
python -B scripts/e68_analyze.py phase2 phase3
python -B verify.py
```

The adapted analyzer checks 96 Phase 2 and 64 Phase 3 reduced rows against the saved per-task summaries, frozen task sets and 32 review labels before running the original paired task-clustered bootstrap (10,000 resamples, seeds 6606/6607). It overwrites the adjacent analysis.json with the same values. The frozen rule declares a lift only when point >= +0.15 and lower 95% bound > 0. Negative differences remain inconclusive under that rule. Analysis files preserve the source's rounding; the private results prose uses coarser rounding. The verifier checks package hashes, row accounting, saved analyses and failure counts without modifying evidence.

## Selection and reproduction boundary

[PROVENANCE.json](PROVENANCE.json) records original SHA-256 values, transformations and source checks; [FILES.json](FILES.json) records selected released bytes. The manifest excludes itself to avoid circular hashes; the parent release manifest should additionally hash FILES.json.

Rows retain task IDs, arm labels, saved success/failure labels, order, counters and numeric timing/usage observations. Free-text notes, reasons, status/setup text, changed file names, hidden-test output, violation details, attempt IDs, raw internal arm aliases and operational timestamps are omitted. Absolute model paths and private pool paths in plans are generalized. Reviewer prose is replaced with a withholding marker. Hashes establish identity, not independent certification.

All 32 brief texts are withheld by default as model outputs on private tasks; only [length/count statistics](brief-statistics.json) and original hashes are selected. Private task prompts, sealed fixtures, hidden tests, reference/wrong solutions, generated patches, full transcripts, reasoning, raw logs, private implementation and third-party source/binaries/weights are excluded. No claim is made that labels can be independently rescored or that inference can be reproduced from this package. No third-party redistribution rights or endorsement are implied.

Credits: Qwen team (Qwen4-35B-A3B); Basalt v0.7.0 by jesdga95 (repository-owner handle recorded in the source context); Bonsai 2.5 and its authors; opencode; llama.cpp for Bonsai serving. Earlier compatibility work used **Niko1221's Strata engine**; it is not an arm in these scored phases. No new model/GPU/API/server action was used for preparation.

Source precision: the results prose reports about 138 tok/s mean per Qwen4 implementation request, while the saved Phase 3 summary records 139.0; both are retained, with no retrospective correction. The results prose rounds bootstrap differences/intervals to two decimals; analysis.json retains its original four-decimal rounding. Neither discrepancy changes a verdict.

The operator's local coding baseline decision is Qwen4 on Basalt writing a brief, then implementing. Bonsai was retired from that path because it added nothing measurable here and brief-assisted implementation averaged 38 s versus 8.5 s (about 4x). These times exclude briefing, review and model swaps; this is a workflow decision, not a measured end-to-end speedup or general model ranking. E39 outstanding follow-ups remain unresolved.
