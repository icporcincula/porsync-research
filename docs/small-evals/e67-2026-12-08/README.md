# E67: fitting Qwen4-35B-A3B on a 16 GB card

Selected compatibility and development evidence, prepared December 8, 2026. Local preparation does not mean publication. Parent integration, shared manifest/index updates, commit/push and anonymous verification remain pending.

**It runs; the original unaided long-context accuracy gates failed.** The original reasoning-off Stage C gate scored 34/36; the fresh low-reasoning gate scored 35/36. Later calculator-assisted stages are separate operating points, not repairs of either failed gate. These are findings about this engine/quantization/gate on this machine, not a verdict on Qwen4 itself.

Read [the stage-by-stage report](report.md), [selected configurations](configurations.json), [reduced score rows](rows/), [saved-score summary](summary.json) and [provenance/redactions](provenance.json). Original-source SHA-256 values identify the consulted records; [package hashes](package-manifest.json) identify the selected artifacts.

## Check locally, without models or services

```sh
python -B analyze.py
```

This checks arithmetic on recorded scores and released-file hashes. It does not rescore model answers, reconstruct a sealed gate, audit calculator expressions independently, or rerun inference. Prompt/answer material, seeds, expressions, raw responses, logs, private code/tests and third-party artifacts are withheld. No model, GPU, paid API or server actions were performed for preparation.

## Chronology matters

Early records describe unrun continuations at their source dates. Later separately authorized calculator stages through 512K and self-compaction are reported as distinct operating points. Later configuration addenda are deliberately excluded from this selected publication, as requested; exclusion does not mean they were unrun. This package publishes no 1M result or capacity maximum.

Credits: Niko1221's Strata engine; the Qwen team; llama.cpp authors and Unsloth for the historical development path. No upstream weights, binaries or source are redistributed. No general coding comparison, production reliability, routing/default change or universal context maximum follows.
