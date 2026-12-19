# Gemma 4 26B A4B versus Qwen4 35B A3B on Basalt, reasoning on (LiveCodeBench v6 additions)

Protocol recorded December 17, 2026, after smoke controls and before any protocol generation or scoring.

## Smoke controls (December 17, 07:22 to 07:35, never scored)

Smoke used the same binary, server arguments and request fields as the protocol, with seeds outside the protocol range.

- Both servers started. Qwen placed 13.4 GiB on the card and 6.2 GiB in RAM (load 20 s). Gemma placed 12.2 GiB on the card and 3.8 GiB in RAM (load 5 s). Defaults printed at start: Qwen `temp=1.0 top_p=0.95 top_k=20`, spec 8; Gemma `temp=1.0 top_p=0.95 top_k=64`, spec 7. Requests override these sampling defaults.
- All 175 prompts were sent with `max_tokens` 1. The longest prompt is 1,738 tokens for Qwen and 1,754 for Gemma, so 32,768 output tokens fit in 40,960.
- Thinking arrives in `reasoning_content`, separate from the final answer in `content`. An easy problem gave thinking, then an answer with a fenced Python block in `content`. No thinking markers appeared in `content` for either model.
- Cap check: at `max_tokens` 512 on a hard problem, both stopped with `finish_reason` `length` and an empty `content` after reaching the cap while thinking. No server wrap-up or forced close appeared.
- Seeds: three runs (same seed, same seed, other seed) gave three different texts for both models. **A seed does not reproduce a sampled reply under this build with drafting on.** Seeds are recorded per row as protocol metadata. They do not let anyone replay a reply.
- Decode in smoke: about 140 to 180 tok/s for both models on short replies.

## Question

Which model solves more of the 175 problems added in LiveCodeBench release v6, with thinking on and a 32,768-token output budget? The answer is reported as paired per-problem outcomes over three seeded sampled repetitions. Both models run on one RTX 5060 Ti 16 GB (32 GB system RAM) under the same Basalt build. There are two arms and no third.

## Models and software

| Arm | Pack | SHA-256 | Source |
|---|---|---|---|
| Gemma 4 26B A4B IT | `Gemma-4-26B-A4B-it-NVFP4-F8.basalt` (18,425,226,881 bytes) | `47b5c5a4fcabee663544a4a6b1f7551bfe780b4925b02b6f1cd0ff5ae8e2db9d` | `jesdga/Gemma-4-Basalt` at revision `cb6c5e5d400c0a0640bc64974449ac3cb367bb8e` |
| Qwen4 35B A3B | `Qwen4-35B-A3B-NVFP4.basalt` (34,384,266,513 bytes) | `82d6bdee6ec49ecf56ba38c55265d698d0954070ca8089c368820c14bfdd9371` | `jesdga/Qwen4-35B-A3B-Basalt` at revision `8d5b27684bcf` (December 6 pack) |

The Qwen pack is the file already on this machine. It matches the SHA-256 on the model card at revision `8d5b276`. The current upstream pack (`09bc931b...`, December 7) changes only the MTP drafter weights. The MTP drafter is not the one-card default, which is DFlash 2. Both pack hashes are checked again before generation.

Engine: the official Basalt v0.7.0 Windows x64 release, already installed at `C:\basalt` and running as the local baseline. Both packs need Basalt 0.6.0 or later. Basalt v0.7.1 to v0.8.0 exist but were not installed. Using v0.7.0 keeps the build the same for both models and for earlier local studies. The v0.7.0 regressions fixed in v0.7.1 affect other packs, other models, slower single-request Qwen decoding and 64-request bursts. None affects the correctness of this setup.

## Server (same for both, one at a time)

`basalt serve --model PACK --alias m --host 127.0.0.1 --port 8197 --max-context 40960 --max-running 1 --thinking-loop-tokens 0 --answer-room 0 --request-lines`

Qwen adds `--kv int8 --ple-io direct`, the recommended KV setting and the baseline's placement. Gemma keeps its default fp16 KV. Drafting stays at each pack's default: DFlash 2 for Qwen, Google's assistant drafter for Gemma. Basalt verifies drafted tokens, and under sampling it uses speculative sampling, which keeps the sampling distribution. Vision is off. Turning off the thinking-loop cut and the answer room means the server never closes the thinking itself. A reply ends when the model stops or the token cap is reached. Basalt's documentation describes both of these server interventions.

The idle local baseline Basalt server is stopped for the run and restarted at the end. E80 stays paused and is not touched.

## Requests

- Prompt: the E20 system and user prompt, unchanged (`lcb_gen.py`). It has one fixed system message. The user message holds the question and either the stdin instructions or the starter-code instructions.
- Matched sampling for both: temperature 1.0, top_p 0.95, top_k 20, min_p 0, repetition penalty 1, presence and frequency penalty 0. Temperature 1.0 and top_p 0.95 are both vendors' defaults. Top_k 20 is Qwen's default. Gemma's own default is 64, so Gemma runs with a tighter top_k than its vendor default.
- Thinking on: `reasoning_effort: "high"` for both. This is Qwen4's template default. The Gemma template has an on/off switch only, and every effort level means on. `reasoning_budget_tokens: 0` explicitly opts out of any thinking budget.
- `max_tokens` 32,768. This counts thinking plus answer. Context is 40,960, so every prompt fits with room to spare (smoke: longest prompt under 8,192 tokens for both models).
- Seeds: `20261217 + 1000 x rep + row_id`, where rep is 1 to 3 and row_id is 1 to 175 in `test6.jsonl` order. Both models get the same seed for the same rep and row. The smoke controls report whether a seed reproduces the same text under this build. If it does not, a seed is still recorded but does not guarantee a rerun reproduces the output.
- One Python attempt per problem per repeat. No tools, no execution feedback, no repair, no retry after a model failure.

## Extraction

Basalt returns the thinking in `reasoning_content` and the final answer in `content`. Code is extracted from `content` only, with the E20 rule: the last fenced Python block, or an unterminated final block. Code written only in the thinking does not count. An empty final answer, for example when the cap is reached while thinking, counts as no code and a fail.

## Order, retries and resumption

Blocks run in the order Gemma r1, Qwen r1, Qwen r2, Gemma r2, Gemma r3, Qwen r3. Each block covers all 175 rows in file order on a freshly started server. A persistent queue appends one line per completed row and never regenerates a row that already exists. It resumes after a crash or reboot. Infrastructure failures (connection loss, server death, a 90-minute request timeout) are retried with the same seed up to three attempts in total, and every attempt is logged. A row that fails three times counts as an error (no code, fail) and is reported.

## Judging

Judging runs after all generation, sequentially, in the validated offline LiveCodeBench judge container from the earlier test (image `sha256:65390d47...`). The container has no network, a read-only root, all capabilities dropped, a non-root user and an 8 GB limit. The judge uses the E20 scorer and LiveCodeBench's own evaluator with a 6-second timeout. A three-item control must reproduce its earlier result first. Generated code runs only in the container.

## Analysis (fixed now)

- Primary: per-repeat pass counts for each model (by difficulty and overall), then the mean over three repeats. The difference is Gemma minus Qwen in mean pass rate. Its 95% interval comes from a problem-clustered bootstrap (10,000 resamples of the 175 problems, each keeping all six of its outcomes, seed 1). A paired permutation test swaps model labels within each problem (10,000 permutations).
- Per-problem solve rate (0 to 3 of 3) for each model, with overlap counts: both solve at least once, only one solves, neither solves. A strict version uses majority (2 or more of 3).
- Per-repeat exact McNemar tests as a secondary report.
- Truncation: rows ending at the cap, split by whether the cap was reached while thinking (empty answer) or while answering. Also rows with no extracted code, and errors.
- Time: total generation wall time per block, median and mean seconds per problem, completion tokens, decode tokens per second as reported by the server (benchmark throughput, not a fixed-length speed test), and wall seconds per solved problem (time per solve).
- Memory: 30-second samples of GPU memory used, free system RAM and Basalt private bytes. Peak and minimum per block, plus the load-time placement lines from the server logs.
- Hashes of the inputs, packs, raw outputs, generated code and judge outputs.

Exploratory only. Nothing here establishes a cause, such as quantization or thinking length. Three repeats measure sampling variance on these 175 problems only. Matched sampling is a choice: neither model is run at its own full vendor default (Gemma's top_k), and the KV formats differ.

## Publication

Public: this protocol, then reduced per-row outcomes (row ordinal, difficulty, pass, finish, has-code, token counts, timing, decode rate per model and repeat) and the analysis script. Withheld: problem text, IDs, prompts, thinking, answers, code, raw logs and weights.

## December 18, 2026 update

Paused at 175 Gemma and 98 Qwen generations. The [answer reserve diagnostic](diag15.md) reused 15 saved Qwen responses. Its 30 new responses are excluded from this protocol. No full comparison score is available.

## December 19, 2026 update

The paired run stopped at 488/1,050. Qwen returned no code on 94/313 attempts. Six selected problems tested separately. No full comparison score. [Diagnostic and checkpoint](ab6.md). No further generations scheduled.
