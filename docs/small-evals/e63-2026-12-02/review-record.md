# E63 source-review closeout record

Original review: **2026-12-01**, read-only. Publication recheck: **2026-12-02**, pinned public text only, no installation, weight download, model request or GPU action.

## Surviving original record

Only the private draft and December tracker row preserve the original closure. A filename/content search of docs/small-evals and accessible tmp text records found no separate E63 source-review note; several unrelated tmp/e35 directories were inaccessible. A stale public draft copy is not independent evidence and was not used or modified.

Recorded tracker row (historical local-publication status):

| E63 Looped Qwen3.8 latent-depth coding eval | closed | Closed 2026-12-01 as `no_supported_16gb_path` after a read-only source review (CUDA path is vLLM at 48 GB+ only; low-bit results are Apple MLX only). Compatibility finding, not a score; no run, local only. Registered 2026-12-01; [draft](e63-looped-qwen38-latent-depth-draft.md). First establish supported 16 GB compatibility; proposed T=1/2/3 comparison controls LoopCD/MTP. Unfrozen, unrun, unscheduled; local public draft only. |

## Identity and credit

Model: **sliderforthewin/Looped-Qwen3.8-27B**, HF revision `121768407da1c98dc883dc5b2390cfaa06d234a3`. Code: **jasontitus/loopedqwen**, commit `7c8cecca78e74cb7c4532446d1d1fbbae367efd9`. Base model credit: **Qwen team**. The card credits **Thinking Machines Lab's Inkling-2-Mini** as architectural inspiration. Repository/account names are retained rather than inferred personal identities. These were source-review identifiers, not frozen execution pins. No upstream source files are redistributed.

## What was checked on 2026-12-02

- Pinned README: PC/cloud section documents 48 GB+ NVIDIA with vLLM, FP8 at 48 GB and BF16 at 80 GB+. Low-memory 8-bit/4-bit/1.76-bit section explicitly uses Apple Silicon and mlx-serve/liblooped_qwen38.dylib. The model card gives the same backend split and layers 24..39 adapter description.
- `install_cuda.sh`: uses vLLM; rejects tensor parallel sizes other than 1; auto-selects BF16 at >=72 GB (also when no GPU is detected) and FP8 otherwise. **Correction:** 48 GB is documented sizing guidance, not an enforced lower-bound check. Below 48 GB the script can still select FP8; that does not establish a supported or working 16 GB configuration. It was read, never executed.
- vLLM plugin README: 48 GB FP8 guidance and single-GPU tensor_parallel_size == 1 requirement. The USER_GUIDE's table also mentions 2 x 24 GB, in tension with that restriction; no multi-GPU support was established.
- Mac installer, model card, implementation wrapper and recursive tree listing inspected as text. No documented GGUF/llama.cpp loader for this adapter was identified in these reviewed paths. This is not proof that no possible port or external implementation exists.

## Limits and corrections

The original draft's categorical claim that the existing stack cannot load it is narrowed to absence of a documented supported adapter route in the reviewed sources. Its rough FP8 weight arithmetic is an estimate, not measured VRAM. No offload feasibility, SM120 compatibility, adapter correctness, runtime load, memory use, throughput, upstream benchmark result, license audit or quality comparison was tested. No evidence of a runtime failure exists. Upstream claims are unreproduced. Disk-space observations in the historical draft do not decide compatibility.

Outcome remains `no_supported_16gb_path`: no supported route was identified for the scoped card at review time. Reopen only with a documented low-bit CUDA path suitable for 16 GB, then freeze a revised plan before execution. Upstream may have changed since 2026-12-01. This says nothing about whether looping improves coding.

## Pinned text sources and fetched-byte SHA-256

- [README.md](https://github.com/jasontitus/loopedqwen/blob/7c8cecca78e74cb7c4532446d1d1fbbae367efd9/README.md) ? `8929da890917cfa9bb97e6c53be8732e55587bba88288b35e8f137ca2b3681f5`
- [install_cuda.sh](https://github.com/jasontitus/loopedqwen/blob/7c8cecca78e74cb7c4532446d1d1fbbae367efd9/install_cuda.sh) ? `b8fbb4de93c95627e1801cc39c171347fec7a2a366ba14db1e025b0eec64d99b`
- [install_mac.sh](https://github.com/jasontitus/loopedqwen/blob/7c8cecca78e74cb7c4532446d1d1fbbae367efd9/install_mac.sh) ? `1782d4607ba9a09be7f259862346e6e8620d5dbe3b317dcba57842858c9cac81`
- [README.md](https://github.com/jasontitus/loopedqwen/blob/7c8cecca78e74cb7c4532446d1d1fbbae367efd9/vllm_looped_qwen38/README.md) ? `8731f117f5724ceb21f657269e0c16d707b46043384583badcc3166c79795f7b`
- [modeling_looped_qwen3_5.py](https://github.com/jasontitus/loopedqwen/blob/7c8cecca78e74cb7c4532446d1d1fbbae367efd9/vllm_looped_qwen38/vllm_looped_qwen38/modeling_looped_qwen3_5.py) ? `ebd64f2ced2c218abd7433b164f1397ba3de7e3cb496941e60e218513fe28b6e`
- [USER_GUIDE.md](https://github.com/jasontitus/loopedqwen/blob/7c8cecca78e74cb7c4532446d1d1fbbae367efd9/docs/USER_GUIDE.md) ? `f9d5454f3d25b383007228cebdd66f1f497932d3bababc50a294b56419ff171e`
- [README.md](https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B/blob/121768407da1c98dc883dc5b2390cfaa06d234a3/README.md) ? `9e35cb13327263833898c8333fe0caae1e332aa643b6648a394cd884ea10ae10`
