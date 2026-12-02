# E62 coding confirmation: inconclusive, closed 2026-12-02

We ran the coding confirmation for HyperStrata on a 16 GB card; it found no detectable difference.

See [results](results.md) for verbatim tables. All three contrasts are inconclusive under the frozen rule: no detectable speed or accuracy difference on these short tasks. This does not establish equivalence, or that HyperStrata is faster or slower for coding. No router or default change. E39 follow-ups remain open.

## Frozen source and credits

Original plan commit `13c7a358`, SHA-256 `763d807b1bd33157624e6bb03841884c70a3ea0bed2a4259c4f2bbe3e6d93f80`. The published plan generalizes local paths, so its released hash differs. Its pre-run authorization note is historical; the run was later authorized and completed. Patchsmith commit `5984826e09acea92bbaee01c5534fd4577f01b51`; HyperStrata commit `43d98a2fd24142f9fe02922136c121e653ed0754`. No additional Patchsmith source redistributed. Credit HyperStrata's theacidblack, Niko1221's Strata engine, llama.cpp authors, the Qwen model authors and ggml-org GGUF provider. The previously recorded PolyStrata lineage is background, not a causal explanation.

## Reproduction boundary

Published: 24 authored tasks, prompts, pristine files, reference/wrong solutions, visible/hidden suites, pool, runner method reference, analyzer/tests, frozen-plan redacted copy, fixtures manifest/hash, results, rows, ledger and saved analysis. Sealed copies are omitted because task modules regenerate them. `fixtures.json` original SHA-256 is `0b18d4d2fffa244d428839ffee4c26d5032d907ebfb8c196ffc78cc9e3be7030`.

The pool uses extracted generic offline scoring helpers. E57 task registry and private harness/runtime dependencies are not distributed. `--disjoint` cannot repeat the earlier private-pool comparison. The runner is a method reference, not turnkey: E57 runner/runtime, private runtime configurations, monitor, model and runtime binaries are absent. It can launch inference if dependencies are supplied; it was not executed for publication. No model runs or GPU use for publication. Published rows permit identical saved-label analysis; generated attempt patches/transcripts are withheld, so historical outputs cannot be independently rescored. Upstream/model rights remain with their authors.

From this directory, CPU-only:

```sh
python -B scripts/e62_confirm.py analyze --tasks fixtures.json --rows rows.jsonl
python -B -m pytest scripts/test_e62_confirm.py -q -p no:cacheprovider
python -B scripts/e62_pool.py --self-check
```

Set `E62_OUT` to a fresh scratch directory before `--materialize`; it replaces its tasks/sealed subdirectories. The scorer self-check requires pytest and Node.js. Regenerated fixture bytes can depend on platform newline conventions for prompt/manifest writes; the published original manifest supplies file-level hashes. The analyzer retains historical `rule_status: proposed_unfrozen`; the frozen source plan is authoritative.

Tasks took tens of seconds, below the 24K and 115K input sizes where pilot time gaps appeared. 24 tasks and two repeats give wide accuracy intervals; one machine, one model, one author. A longer-context follow-up requires a new protocol. See [provenance](provenance.json) for original hashes and transformations.
