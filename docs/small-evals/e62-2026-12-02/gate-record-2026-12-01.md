> Publication note (2026-12-02): compatibility gate and development pilot only, no coding result. The historical protocol remains unfrozen. Stages 1 and 2 have since run; 24 fresh confirmation tasks were authored and self-checked, but the 144-attempt coding confirmation has not run. Historical preparation holds below describe their original session. See README.md for current scope and exclusions.

# E62 compatibility gate record (historical local record; selected publication 2026-12-02)

Date: 2026-12-01. Scope: protocol stage 1 only. No scored results. The pilot ran afterwards; see the sections at the end.

Pins: llama.cpp v1.1.0 (`17152752…`), HyperStrata `43d98a2fd24142f9fe02922136c121e653ed0754`, model `Qwen3.6-35B-A3B-Q4_K_M.gguf` (sha256 `f4ffe03c…ed8c8`, from `ggml-org/Qwen3.6-35B-A3B-GGUF` @ `52f9f9b8…`). Everything lives in `[private run directory]`.

## Result

| Arm | Plain reply | Tool call | Effective KV (from log) | Min available RAM | Guard stops |
|---|---|---|---|---|---|
| A llama.cpp, q8/q8 | `pong` | `get_weather{"city":"Paris"}` | requested q8_0; the log at default verbosity does not print it, so unconfirmed | about 9.2 GiB | none on the final run |
| B HyperStrata, q8_0 | `pong` | same | q8_0 (544 B/row) | about 4.1 GiB | none |
| C HyperStrata, q4_0 | `pong` | same | q4_0 (288 B/row) | not recorded per run; no guard stop | none |

Both HyperStrata arms: 6,634 of 10,240 routed experts in VRAM (10.9 GiB), 1,024 MiB RAM held for the 5.9 GiB of experts outside VRAM (the default; the remainder comes from the file cache). Reasoning content is returned separately from content (reasoning on).

## Failures kept as evidence (`[private run directory]`)

Earlier attempts tripped the 2 GiB available-RAM guard because the machine started with about 12 GiB available and many apps open:
- Arm B (default): 1,444 MiB.
- Arm B (`--ram-experts-mib 6000`): 1,541 MiB. The cap did not help. It was reverted.
- Arm A (mmap): 2,022 MiB and 1,572 MiB. The mapped model file was counted as in use.
- Arm A attempt 1 used `-ngl 99`, which overrode `--fit` and broke the VRAM reserve.

The user closed memory-heavy apps and arms B and C then loaded cleanly with the protocol flags unchanged (16.5 GiB available at start).

## Deviations to carry into the protocol

1. Arm A uses `-lm none` (no mmap). Without it, arm A needs about the whole 20 GB file resident and fails the RAM guard. The CLI is `--load-mode`, not `--no-mmap`.
2. Possible issue with "no draft" for arms B and C: `--no-draft` is passed, but the server still reports `drafts accepted n of m`. That looks like HyperStrata's prompt-lookup guessing (`--lookup`, default 3). The protocol needs `--lookup 0 --window 1` for a truly draft-free arm, or an explicit statement that lookup guessing is part of the arm. Decide before the pilot.
3. Arm A's effective KV type is not log-confirmed. Raise the log verbosity or read `/props` at the start of the pilot.

## Not yet done

The pilot was authorized separately and has run (see below).

## Deviations recorded after the pilot (2026-12-01)

Resolved from the "deviations to carry" list above, plus pilot-time changes. None is a frozen-protocol amendment yet; the plan stays `draft_unfrozen_unrun`.

1. Arm A uses `-lm none` (no mmap).
2. Arms B and C use `--lookup 0 --window 1`; `--no-draft` alone still allowed prompt-lookup guessing.
3. Arm A's KV type is still unconfirmed. The pilot ran arm A with `-lv 3`, but its logs (`[private run directory]`) contain no KV-type line, so q8/q8 is requested, not confirmed. Any later claim must say so.
4. Prompt-prefix caching is on by default in llama.cpp v1.1.0, so arm A ran with `cache_prompt:false` per request and `-cram 0`. The first arm A short block leaked the prompt cache and was discarded; the evidence is kept (`rows-INVALID-prompt-cache-leak-shortA.jsonl`, `ledger-invalid-1.jsonl`, `logs-invalid-1\`).
5. Execution was arm-blocked per cell with rotated arm order (short ABC, medium BCA, long CAB), not interleaved permutation counterbalancing.

## Development pilot outcome (2026-12-01)

Authorization: the user's go covered the 108-attempt pilot only. It is complete. Nothing is published.

Design: synthetic retrieval sentinel, 3 arms x 3 cells x 6 probes x 2 repeats, 512 output tokens, 300 s per request, thinking off, seed 6262, temperature 0. Not coding evidence.

| Cell (configured / target input) | A llama.cpp q8/q8 | B HyperStrata q8_0 | C HyperStrata q4_0 |
|---|---|---|---|
| short 8192 / 4096 | 12/12, 40.3 s | 12/12, 22.7 s | 12/12, 23.0 s |
| medium 32768 / 24576 | 12/12, 253.8 s | 12/12, 104.3 s | 12/12, 122.9 s |
| long 131072 / 114688 | 12/12, 1612.6 s | 12/12, 690.6 s | 12/12, 1023.6 s |

Elapsed seconds are totals per 12-attempt block. Prompt tokens were identical across arms within each cell (4094, 24569, 114788), so the 1% parity check passes. No reasoning leak, timeout, guard stop or OOM. Minimum available RAM 8595 MiB; minimum free VRAM 1093 MiB against the 1024 MiB stop line.

Reading: all arms scored 100%, so there is no accuracy information. Elapsed time favors HyperStrata at 24K and 115K, and q8 over q4 in this setup. No throughput ratio or claim is licensed; accounting-complete rates come only from `e62_offline.summarize` on the confirmation stage.

## Still needs a separate go

The 144-attempt coding confirmation (tasks not yet authored, 48-hour ceiling) and E63. The proposed "promising" rule (paired throughput-ratio 95% lower bound above 1.10, accuracy lower bound at least -0.05, task-clustered bootstrap, 10,000 resamples, seed 6262) is not frozen. No router or default change is licensed.
