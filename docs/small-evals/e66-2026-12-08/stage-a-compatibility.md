> Selected historical record, prepared 2026-12-08. E66 is stopped at 224/256 Stage B rows. All 128 recorded Patchsmith rows used the base harness, not v5. No comparative claim. Historical prospective/authorization statements describe their original date; they do not authorize new work. See [current status](README.md).

# E66 Stage A - compatibility smoke, 2026-12-03

Status: **development only, not scored evidence**. One trivial synthetic fixture, 1 attempt per cell, no hidden tests. It shows that the plumbing works, not that either harness or model is good. E66 remains unfrozen; Stage B has not started and needs its own freeze and go.

## Setup actually used
- Hardware: RTX 5060 Ti 16 GB, exclusive GPU, one server at a time, `-c 32768 -np 1 --jinja -ngl 99`, no MTP, no CPU expert offload, loopback only.
- Inkling 2 Mini UD-IQ3_XXS: llama.cpp `build-master` (b50), port 8090, temp 1.0, top_p 1.0, top_k 0, min_p 0. Thinking left at server default.
- Ternary Bonsai 2.5 27B PTQ1_0 (no MTP head): PrismML `prism-b12178-03ec600`, port 8092, temp 1.0, top_p 0.95, top_k 20, min_p 0, presence_penalty 0.
- FreeHand `890235e3...` (version 0.1.0) in WSL2 Ubuntu 24.04, provider `openai-chat`, `reasoning_effort` medium, compaction off (upstream default), `context_window` 32768 and `request_extra.max_tokens` 8192 set explicitly. Patchsmith `5984826` run natively on Windows via `implement_local` (router off, 25 turns, 24,000 input budget, 8192 completion cap).
- WSL needed `networkingMode=mirrored` to reach the host server (NAT mode was blocked by the Windows firewall and no admin rights were available). The change was temporary; `.wslconfig` was restored afterwards.

## Results
| Check | Inkling | Bonsai |
|---|---|---|
| FreeHand: native tool call, continuation, edit, clean finish | pass (4 requests, tests green) | pass (4 requests, tests green) |
| FreeHand: unprompted context edit | none (0 edits, 2 runs) | none (0 edits) |
| FreeHand: forced context-edit probe, later request reflects edit | pass (2 edits; input 3,812 -> 2,562 tokens) | pass (1 edit; model described what it shortened) |
| Patchsmith: tool turns, edit, clean finish | pass (5 turns, 11 s, tests green) | pass (5 turns, 7 s, tests green) |
| FreeHand `trace --verify` | 4/4 rebuild exactly | 4/4 rebuild exactly |
| Peak VRAM at 32K | about 15.9 GB (no desktop headroom) | about 8.4 GB |

## Findings that affect the freeze
1. FreeHand sends no `max_tokens`, sampler or reasoning field by default, and its context meter has no window for a local model name. Both were set explicitly (above); the freeze must pin them. Sampler comes from the server for both harnesses.
2. FreeHand's `usage` reports cost 0.0 with token counts; there is no energy model, so local dollar cost remains unavailable.
3. The harnesses run in different OS environments (WSL2 versus native Windows). Stage B needs equal containers/VMs as drafted; this smoke does not establish equivalence.
4. Inkling at 32K fills the 16 GB card, so desktop headroom is gone; Bonsai has about 7 GB spare. Whether Inkling needs a smaller context is a freeze decision.
5. Context pressure never occurred on these tasks, so memory-management efficacy is untested; the unprompted edit rate on real tasks is still unknown.
6. Not exercised: malformed-call and empty-turn classification, multi-file repositories, long tasks, load-inclusive timing, warm-up parity, and the 1,200 s / 65,536-token caps. Patchsmith's per-request token usage was not extracted for this record.

## Withheld artifacts

Raw event logs, wire requests, server logs, Patchsmith summaries and synthetic inputs remain private. The earlier no-publication wording is historical; this selected record is prepared locally for later reviewed publication.
