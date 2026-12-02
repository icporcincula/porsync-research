> Historical unfrozen draft, closed 2026-12-01 as `no_supported_16gb_path`; published 2026-12-02. No run or scores. Future-work/no-publication wording below is historical and superseded only for this selected closeout. See review-record.md for source re-verification and corrections; no historical claim is silently upgraded to a measurement.

﻿# E63 - Looped Qwen3.8-27B: does latent depth improve useful coding throughput?

Created 2026-12-01. Status: **closed 2026-12-01 - `no_supported_16gb_path` (Stage A source review; unrun, no results)**. Next available study number after E62. User requested registration as the next eval idea; this is not a scheduled job or authorization to install, download weights, access the GPU, train, collect trials or publish. E62 preparation and E61 remain separate.

## Question

Does adding recurrent latent passes to a frozen Qwen3.8-27B improve test-verified coding success per unit of wall time on our constrained machine? Measure whether fewer visible reasoning tokens translate into useful work once the additional per-token computation is included.

Source: [sliderforthewin/Looped-Qwen3.8-27B](https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B), model card reviewed 2026-12-01; [linked implementation](https://github.com/jasontitus/loopedqwen). These are discovery references, not pinned execution artifacts. The card explicitly credits Inkling-2-Mini and describes an adapter over a frozen base with switchable latent passes. Its throughput and benchmark claims are upstream reports, not reproduced findings. Pin revisions, licenses, configurations and hashes before execution; verify implementation support rather than relying on the card.

Our earlier Inkling studies motivate the question but did not isolate the causal effect of looping. Existing Inkling/Bonsai results are context, not matched E63 control observations; do not pool them with fresh E63 data.

## Stage A: compatibility before benchmarking

First establish a supported path on the RTX 5060 Ti 16 GB. The card describes MLX on Apple hardware and vLLM on CUDA; low-bit Mac memory figures do not establish CUDA fit or compatibility. Check runtime/backend, SM120 support, quantization, adapter loading, recurrent state/cache behavior, context headroom and reasoning/template support. Record RAM, VRAM and any CPU offload. A load failure or infeasible configuration is a compatibility finding, not a zero coding score.

Do not assume the existing GGUF/Bonsai or llama.cpp stack accepts this adapter. If no supported configuration fits, stop with a documented feasibility outcome; larger hardware or a runtime port requires a revised scope. No acquisition or runtime work has been performed for this draft.

### Stage A source review outcome (2026-12-01, read-only)

Public metadata and text only: no download, install, GPU use or model request. Pins seen: HF `sliderforthewin/Looped-Qwen3.8-27B` revision `121768407da1c98dc883dc5b2390cfaa06d234a3` (MIT, base `Qwen/Qwen3.8-27B`, adapter `v3.1/ckpt_200.safetensors`, `ckpt_final.safetensors` 239.8 MB, `model-mtp.safetensors` 810.1 MB); GitHub `jasontitus/loopedqwen` main `7c8cecca78e74cb7c4532446d1d1fbbae367efd9` (MIT). Not frozen pins.

- **CUDA path is vLLM only**, with a plugin that requires tensor-parallel 1. Its installer chooses BF16 base at 72 GB or more VRAM and FP8 base (`Qwen/Qwen3.8-27B-FP8`) at 48 GB or more. Nothing documented targets 16 GB.
- **The low-bit rows are Apple-only.** The 8-bit, 4-bit and 1.76-bit Bonsai figures come from MLX on Mac via `liblooped_qwen38.dylib`; they do not transfer to the RTX 5060 Ti.
- No GGUF or llama.cpp route exists in the card or installer; the adapter wraps layers 24..39 of a 27B dense base, so the existing llama.cpp/HyperStrata stack cannot load it.
- A 27B dense base is roughly 27 GB at FP8, well over 16 GB VRAM even with offload being the only route, and offload would make timing incomparable to the upstream claims.

**Provisional outcome: `no_supported_16gb_path` (compatibility finding, not a zero score).** Per this draft, stop with a documented feasibility outcome. Options needing a revised scope and the user's go: larger or rented hardware (not subscription-only), a runtime port to a low-bit CUDA/GGUF path, or an Apple-silicon run. Disk free on C: is about 37 GB, so even a base download would be tight. The upstream throughput and accuracy numbers remain unreproduced vendor claims.

## Stage B: proposed controlled comparison

Use one pinned base, quantization, adapter checkpoint, runtime, template, sampler, context, output budget and coding harness. Proposed primary arms are T=1, T=2 and T=3, with LoopCD disabled and the same explicit MTP policy in all arms. Verify the T=1 wrapper against stock-base behavior on development probes before calling it a stock control. If the implementation cannot hold MTP policy constant, amend the comparison before freezing it.

Loop depth is the intended primary variable. The adapter is trained: this evaluates the released adapter plus extra passes, not a general claim that looping arbitrary frozen layers helps. LoopCD guidance and MTP acceleration are separate secondary ablations on a bounded development pool; do not silently enable the plugin's combined default in only one arm. Any combined recommended-profile test must be reported as a package comparison.

Proposed scored pool: 24 fresh, independently testable repository tasks, two attempts per arm (144 planned attempts). This size is provisional and must be checked against time and precision requirements before freeze. Keep development probes separate, protect tests/configuration, seal task and reference hashes, balance arm order within tasks, use one request at a time, and give all arms the same turn, token and wall caps. Do not reuse exposed E44/E57 fixtures as fresh validation or select a winning depth on the scored pool.

## Outcomes and analysis to freeze

Primary: independently verified pass rate and verified tasks per elapsed hour, counting failed/time-limited attempts in elapsed work. Report paired task-level uncertainty; repeated attempts are clustered within tasks. Report each prespecified depth against T=1 and disclose multiple comparisons. Freeze any practical accuracy margin and throughput decision threshold before collection; until then there is no advance rule.

Secondary: end-to-end latency, reasoning/final tokens where observable, request/turn counts, caps, stalls, retries, prefill/decode timing, peak RAM/VRAM and MTP acceptance where available. Separate load/warm-up from steady-state timing and report both. Retain interrupted compute, missing cells and exclusions explicitly. Fewer tokens or higher decode tokens/s alone does not establish higher coding throughput. A fixed output cap answers a budget-constrained question; disclose truncation and avoid equating it with intrinsic model quality.

## Next handoff and evidence

Next action is a read-only source/compatibility review, then a frozen feasibility plan. Runtime/model/harness pins, a supported 16 GB path, development probes, fresh tasks, runner/scorer, resource ownership and analysis thresholds remain open. No results, promotion, router/default change or website article exists for E63.

Selected original draft mirrored locally into the public-evidence checkout with source/released hashes. Publication is outside this registration request: reconcile the selected artifact with current public main, review it, then commit/push and verify anonymous availability when publication is authorized. Do not publish from the stale dirty draft checkout. Withhold private fixtures, references, code and traces; any later results/configurations/analysis changes must update the public evidence record. E39 outstanding follow-ups remain unresolved.
