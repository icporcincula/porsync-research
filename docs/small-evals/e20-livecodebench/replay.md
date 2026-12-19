# Qwen4 answer space and repeatability on a 16 GB GPU

December 19 follow-up. [Basalt v0.9.0 replay and speed](basalt09.md). On six prompts, reproducible mode with swaps off and a fixed expert cache matched 24/24 restart comparisons at about 16% lower median decode speed than default scheduling.

December 19, 2026. The [paired study](ab6.md) stays stopped at 488/1,050. These checks use separate files and have no grades. No original response or score changed.

## Why the final answer disappeared

The original Basalt v0.7.0 launcher set `--answer-room 0`. Its requests also supplied `reasoning_budget_tokens: 0`, which explicitly bypasses the server reserve. Either setting alone allows reasoning to consume the entire 32,768-token output. In a four-way offline check of the installed Service.answer_budget function with a 16-token transition, only setting the reserve to 8,192 **and** removing the field produced a thinking limit.

The [proposed request helper](reserve_answer.py) makes both changes on copies and leaves the original study alone. We checked the transformation against all 175 prompts and three seed schedules offline. One live smoke request on ordinal 6 at temperature 1 and top-k 20 confirmed the server logged 24,560 thinking tokens, leaving 16 for the transition and 8,192 for the answer. It stopped naturally at 183 output tokens. This checks the configured limit. The [earlier forced cases](diag15.md) provide the delivery evidence. Just one of 20 retries on the earlier truncations passed, so answer space alone cannot promise correct code.

## What reaches the engine

Same Qwen4-35B-A3B NVFP4 pack as [the six-case diagnostic](ab6.json), RTX 5060 Ti, Windows, one slot, direct PLE reads, 40,960 context, drafting and loop detection disabled. We used the packaged Python server with a local wrapper logging ProcessEngine.sampling_keys at generate entry. At temperature zero the serializer omitted temperature as documented for greedy decoding. It retained top-k 1, top-p 0.95, min-p 0 and the requested seed. At 0.01 it explicitly included temperature. These are server-side keys. We did not inspect native sampler state, logits or token IDs.

Each block used the same six selected ordinals in order (6, 22, 48, 25, 84, 73), identical messages and first-repetition seeds. Short probes kept the explicit zero reasoning budget, high effort and a 128-token cap. We compared the exact pair of reasoning and final strings with absent fields treated as empty. All short probes reached the cap. They measure repeatability only.

- Within each default server, run two greedy blocks (zero) then two blocks at temperature 0.01 (tiny), always top-k 1. Plain uses int8 KV. A separate server uses fp16 KV.
- Compare the first plain greedy block with another fresh default launch (default2). This reuses six observations.
- Start two fresh int8 servers with `--reproducible` (fixed1 and fixed2). On each run a greedy block then a sampled block at temperature 1 and top-k 20. The sampled comparison has no default fresh-start counterpart.

## Results and limits

No within-server pair matched under the default engine scheduling (0/6 per temperature and cache combination, 0/24 overall). Across two fresh starts, the greedy block matched only ordinal 6 under both default scheduling and `--reproducible`. With that flag the sampled block matched 0/6. Startup RAM expert planning differed between default starts (10.0 and 10.3 GB). Both reproducible launches showed 10.3 GB. These observations cannot isolate a sampler defect.

After seeing those results we added an exploratory within-server comparison. On one fresh int8 server we kept `--reproducible` and set `--adapt-swaps 0 --peer-adapt-swaps 0`. We verified the flags on the engine process. We sent the greedy block twice followed by the sampled block twice. The Qwen4 model notes describe adaptive placement on 16 GB cards, while the package configuration index labels these controls Flash-Next only. Actual per-token expert placement was not traced.

All six greedy repeats and all six sampled repeats matched within that launch. We then restarted with the same flags and replayed the first three blocks in order (greedy twice, sampled once). Each restart row compares the corresponding block across launches. The repeated greedy block covers the same prompts, so these counts are dependent. Automatic RAM expert plans were 10.3 and 10.5 GB.

All 18 restart comparisons matched, six in each block. Across the entire diagnostic there were 120 short generations and one answer-reserve smoke request.

## How to use this

Use the helper's replay_reference configuration for short Qwen4 diagnostics. Check equality on a short block before relying on seeded comparisons. The answer reserve and replay checks were separate. The combined profile was checked offline against the server arguments and request transformation, with no long-answer quality or speed trial. Keep the original study stopped. Any future change in budget or placement belongs in a separate protocol.

The swap settings are a plausible explanation for the improved consistency. We did not isolate each flag, test swaps alone, or establish the source of any wrong answer. The six selected prompts, fixed order and short prefixes cannot establish full-answer determinism. The check includes no throughput claim, accuracy comparison, or evidence about Gemma.

Run [replay.py](replay.py) with [replay.csv](replay.csv) to recount the equality flags. The [hash record](replay.json) covers private files. Ordinals replace identifiers. Verifying text equality, server logs or the original requests requires withheld material. No model, prompt, solution or benchmark text is distributed.
