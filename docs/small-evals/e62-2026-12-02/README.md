# E62: HyperStrata on a 16 GB card

**Confirmation completed: inconclusive, closed 2026-12-02.** See [the confirmation package](confirmation/README.md) and [results](confirmation/results.md). No detectable speed or accuracy difference on these short tasks; no faster/slower coding claim or router/default change.

The following gate/pilot record is historical: Published 2026-12-02 from saved records; no new model runs or GPU use for publication.

We checked whether HyperStrata even runs cleanly on a 16 GB card; it does, and the pilot says nothing yet about coding.

Three arms each returned a plain reply and a tool call on one RTX 5060 Ti 16 GB. Both HyperStrata arms held 6,634 of 10,240 routed experts in VRAM. The synthetic retrieval pilot completed 108 accepted attempts: 3 arms x 3 context cells x 6 probes x 2 repeats. Every cell and arm scored 12/12. See [the pilot outcome table](pilot-outcome.md) and [gate record](gate-record-2026-12-01.md).

## Configuration and credit

HyperStrata by **theacidblack**, pinned at `43d98a2fd24142f9fe02922136c121e653ed0754`; llama.cpp v1.1.0 (gate-record revision prefix `17152752…`); Qwen3.6-35B-A3B Q4_K_M GGUF by the **Qwen team**, GGUF build by **ggml-org** (repository revision prefix `52f9f9b8…`; model SHA-256 recorded in the gate as `f4ffe03c…ed8c8`). These abbreviated gate identifiers are not complete artifact hashes; no missing bytes are inferred. [Source manifest](source-manifest.json) preserves full upstream reviewed-text hashes. Upstream code and weights are not redistributed.

Credit Niko1221's Strata engine. The pinned HyperStrata README describes a fork of PolyStrata based on `0.1.45-poly.10`. No broader fork-lineage claim is made here. Author-reported 8 GB laptop speed is background, not our baseline.

A: llama.cpp requested q8/q8 KV, `-lm none`, `cache_prompt:false`, `-cram 0`; effective KV type is **not log-confirmed**. B: HyperStrata q8_0 KV. C: HyperStrata q4_0 KV. Both HyperStrata arms used `--lookup 0 --window 1` to disable prompt-lookup guessing. Thinking off, seed 6262, temperature 0, 512 output tokens, 300 s request cap.

## Failures retained

Earlier loads hit the 2 GiB available-RAM guard until memory-heavy apps were closed. Arm A needed `-lm none`; `-ngl 99` broke the VRAM reserve. The first arm-A short block leaked prompt-prefix cache and was discarded. Its rows and ledger are retained under explicitly INVALID names, separate from the 108 accepted rows. Raw server/monitor logs stay private; the gate record reports these observations.

## What this does not show

The **144-attempt coding confirmation is now complete and inconclusive**; its tables are in [results](confirmation/results.md). The pilot alone licensed no coding inference. All arms scored 100%, so the sentinel carries no accuracy information. Elapsed time favoured HyperStrata at 24K and 115K input and q8 over q4 in this setup. Arm blocks ran in rotated order, not interleaved; host and file-cache state can matter. One machine, one model, one author. Arm A's KV precision remains requested, not log-confirmed. This cannot be extrapolated to an 8 GB card. No router or default change; E39 outstanding follow-ups remain unresolved.

24 fresh confirmation tasks were authored and self-checked: 8 new-script, 8 single-file repair, 8 multi-file change, each family 4 Python and 4 JavaScript. Checks covered no-op failure, reference passing, wrong-solution failure, repeat determinism, tamper detection, and disjointness against earlier pools. Recorded `fixtures.json` SHA-256: `0B18D4D2FFFA244D428839FFEE4C26D5032D907EBFB8C196FFC78CC9E3BE7030`. These are author self-checks, not independent validation. Task modules, prompts, hidden tests, reference and wrong solutions are now in the confirmation package. Sealed copies are regenerated rather than redistributed.

## Inventory, transformations and reproduction limits

- Historical [protocol draft](protocol-draft.md) is **unfrozen**, not an amended frozen confirmation protocol. `plan.json` deliberately retains `draft_unfrozen_unrun`, null pins and execution disabled; it describes the original planning snapshot, not current run status. Gate and pilot records supersede historical unrun wording. Its proposed interleaved schedule was not the pilot execution order.
- `rows.jsonl` and `ledger.jsonl` are byte-identical accepted pilot records; the two invalid-block files are also byte-identical. They contain synthetic sentinel outputs and telemetry, no confirmation tasks. Logs, model weights, credentials, personal information and environment values are excluded.
- `scripts/e62_offline.py` and its nine unit tests are CPU-only. Only its default plan path was adapted to this package. Its schedule is a planning schedule; saved `order_in_block` and the gate record describe actual blocked order. Its development rates are not coding rates or confirmatory inference.
- `scripts/e62_pilot.py` is a **method reference that launches local inference if run**. Machine paths were generalized; it needs private runtime configurations and a resource monitor. It was not executed for publication. This is not a turnkey inference reproduction.
- Gate machine paths were generalized and current-scope banners added; historical observations preserved. Protocol relative links were repaired and scratch paths generalized. [Provenance](provenance.json) records original and released SHA-256 hashes and every transformation. Confirmation additions have separate provenance; private runtime dependencies and raw transcripts remain excluded.

Offline inspection from this package directory (standard library only):

```text
python -B scripts/e62_offline.py check
python -B -m unittest discover -s scripts -p test_e62_offline.py
```

Saved-row accounting is reproducible; absent raw logs and runtime dependencies limit independent hardware verification. Upstream/model rights remain with their authors. No blanket license to third-party materials is asserted.
