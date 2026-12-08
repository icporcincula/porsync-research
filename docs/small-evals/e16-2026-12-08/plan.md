# E16 historical plan and implemented methods (selected digest)

This is a retrospective selection of an unfrozen proposal and saved run notes, not a confirmatory freeze. Human description labels, judge calibration and a human scorer audit were planned but were not performed. No further runs are authorized by this release.

The question was whether a source dictionary with function descriptions helps Qwen3.5-9B locate a function more often while reading less than grep/glob, and how this differs on a frontier control. Localization means returning a ranked list of functions, not repairing a bug.

## Historical hypotheses (not frozen)


| ID | Prediction | Refuted if |
|---|---|---|
| H1 | At 9B, D beats G on func@5 by ≥ 10 points | gain < 10 points, or the CI includes 0 |
| H2 | At 9B, D reads ≥ 40% fewer tokens per task than G | < 40% fewer |
| H3 | For Claude, D − G on func@5 is < 5 points | ≥ 5 points |
| H4 | The 9B gain (D − G) is ≥ 2× the Claude gain | < 2× |
| H5 | Going from D to DS costs the 9B model more func@5 than it costs Claude | the drop is the same or smaller for 9B |
| H6 | At 9B, J ≥ S on func@5 (one precise tool beats a static map) | S beats J beyond the CI |
| H7 | Median incremental update costs < 10% of the first build | ≥ 10% |


## What actually ran

Eleven local arms on the same 51 task/base-commit pairs, 50 with function gold: G grep/glob; B BM25 lexical function search; X Xerj lexical search; M module-docstring map; S PageRank signature map; K approximate AST call graph; J Jedi go-to-definition; D fresh dictionary; DS stale descriptions; DQ read-only DuckDB catalogue; ORA reference file paths with restricted read/submit tools. ORA lacks grep/glob and is not a ceiling.

The implementation used Python AST rather than tree-sitter, name-based call edges, in-memory dictionaries rather than the proposed DuckDB store, deterministic module docstrings and BM25 over descriptions rather than generated concept entries. DQ separately exposed a read-only DuckDB catalogue.

Qwen3.5-9B ran locally, temperature zero, thinking off, seed 1601, configured 32,768 context, 28,000 prompt cap, 1,024 output tokens per call, 15 navigation calls plus submit and at most five ranked functions. Full scored local batches had three signature-map context caps, three module-map context caps, and turn-cap stops in X and DQ. The first 20 resumed rows of the four-arm batch lack their original task-file hash. Source manifests and traces remain private.

Four Sonnet 5.5 subscription controls covered G/S/D/DS; G and D repeated on a 20-task sample. First-pass G protocol failures were retried under the recorded recovery policy, not silently converted to correct localization. No human scorer audit was completed. Public benchmark exposure is unknown. One task has file-only gold.

The proposed reading metric was distinct tool-output tokens. Available output-character and prompt-token totals including replays are proxies, not that endpoint. Description quality, incremental-update cost and judge calibration remain unresolved. Nothing here is a confirmatory hypothesis verdict or a general navigation ranking.
