# Why Qwen4 ran out of room on LiveCodeBench

December 19 follow-up. [Answer reserve and replay](replay.md). The 8,192-token answer reserve was verified. With reproducible mode and expert swaps disabled, all 12 short repeat pairs and 18 restart comparisons matched across six prompts.

December 19, 2026. The [paired Basalt study](basalt-reasoning.md) stopped at 488 of 1,050 planned generations. Its scores remain unknown. We preserved every completed response. The new diagnostic below is separate.

## What happened in the original run

Qwen4 hit the 32,768-token limit 95 times in 313 attempts. In 93 cases the API returned reasoning with an empty final answer. In one more it returned text without extractable code. The remaining capped answer contained code. Every uncapped Qwen answer yielded code. The 94 attempts without code consumed 17,167 of 23,685 request seconds, about 72% of Qwen time. Request times can include loading and exclude downtime.

| Saved block | Completed | At limit | No code |
| --- | ---: | ---: | ---: |
| Gemma 4 26B round 1 | 175 | 8 | 8 |
| Qwen4 35B round 1 | 175 | 49 | 49 |
| Qwen4 35B round 2 | 138 | 46 | 45 |

Across the 138 repeated Qwen problems, 89 delivered code twice, 42 missed twice (37 hard, five medium), four missed only on the first attempt and three only on the second. Round two stops partway through the ordered file. The missing 37 problems and all later blocks are excluded. These counts describe delivery only.

The requests matched [Qwen's thinking settings](https://huggingface.co/Qwen/Qwen4-35B-A3B) with high effort, temperature 1, top-p 0.95, top-k 20, min-p 0, presence penalty 0 and repetition penalty 1. Basalt 0.7.0 treats an explicit zero reasoning budget as opting out of the answer reserve. The protocol also disabled answer room and loop intervention. A single shared limit allowed thinking to use the entire output. That explains how a response can end without code. It does not explain why particular problems take so long or establish a model defect.

## Six-problem check

We chose six previously inspected [diagnostic](diag15.md) problems with known outcomes. Rows 22 and 25 (medium) and 73 (hard) had hit the limit in round one. Rows 6 (easy), 48 and 84 (hard) had passed. The earlier 8,192-token reserve had delivered code on all ten previously capped problems in each of two configurations, with one pass across 20 retries. These are deliberately selected cases, unsuitable for estimating benchmark accuracy.

One new sample per problem per configuration in order 6, 22, 48, 25, 84, 73. Same messages, sampling requests, high effort and round-one seeds as the original, with a 12,288 context, 8,192 total output cap and 4,096 thinking budget. The shorter cap is a diagnostic choice. It changes the task and can cut useful reasoning short. Seeds do not guarantee the same sample. Runs used a single RTX 5060 Ti 16 GB.

1. Basalt 0.7.0 NVFP4 with DFlash 2, spec 8 and int8 KV.
2. Same pack with spec 0 and int8 KV to disable drafting.
3. Same pack with spec 0 and fp16 KV to change cache precision relative to step 2.
4. llama.cpp e339c7d31, Unsloth UD-IQ2_XXS GGUF with the per-layer embedding table on CPU, Jinja, reasoning on and high effort. The weights, template handling, budget enforcement and sampler implementation can differ. This cannot identify an engine effect.

Each Basalt block also started with six ungraded temperature-zero requests capped at 128 tokens without a thinking limit. We compared the returned reasoning and final text exactly against plain int8, including any early answer. This checks short responses requested at temperature zero. A difference does not establish a wrong answer. A match cannot validate long-context or sampled behavior.

## What passed

All four configurations passed rows 6 and 84 and failed rows 22, 25, 48 and 73. Each scored 2/6. Across the three earlier truncations, all 12 retries yielded extractable code and zero passed. One previously passing control, row 48, failed in every configuration. The isolated Docker judge matched its known control. We verified the answers against the saved extractions and checked verdicts by problem ID and file order.

All 18 Basalt responses finished normally. Each configuration logged five forced wrap-ups at 4,096 thinking tokens. The llama.cpp launch requested the same reasoning budget, but we could not confirm the exact cutoff from its log. Three of its six replies reached the overall limit (48, 25 and 73). Two of those ended with an open code fence (48 and 73). The extractor accepts an unfinished block, so code presence alone cannot establish completeness.

## Can we reproduce the short replies?

None of the six initial 128-token responses matched between drafting on and off with int8 KV. None matched between plain int8 and plain fp16 either. We then ran [48 more ungraded requests](ab6_repeat.csv) with int8 KV. For each drafting setting, we sent the same six prompts twice at top-k 20 and twice at top-k 1. Within each pair the complete request matched, including temperature zero and seed. Each comparison requires both reasoning and final text to match exactly.

| Requested top-k | Drafting on, same settings | Drafting off, same settings | On vs off, first and second passes combined |
| --- | ---: | ---: | ---: |
| 20 | 1/6 | 0/6 | 0/12 |
| 1 | 0/6 | 0/6 | 0/12 |

Only one of 24 within-configuration pairs matched. This makes cross-configuration differences hard to interpret. We checked the request payloads. We have no trace of the effective sampler or token logits, so the cause of the variation is unresolved. These short checks do not show that drafting or cache precision caused a grading failure.

## What to fix first

Keep the original run stopped. For a revised protocol, reserve answer space explicitly and remove the explicit zero reasoning budget. Record final-answer delivery separately from test passes. The earlier reserve and this shorter budget both recovered code, with little success on the selected failures. Neither establishes an optimal budget. Before using seeded comparisons to diagnose the engine, verify how the server applies temperature and top-k and establish a repeatable reference. There is no observed accuracy gain here from disabling drafting or switching to fp16. Six selected problems and one sample per configuration cannot establish equivalence or predict the full score.

## Reproduction limits

Run `python ab6.py` beside [the repeat checks](ab6_repeat.csv), [the paused rows](paused488.csv) and [the diagnostic rows](ab6.csv). The greedy_matches_plain field compares each Basalt arm to plain int8, with a blank for llama.cpp. Timing covers sampled requests only. Loading, prefix caching, fixed block order and concurrent weight hash checks during the first block make speed comparisons unreliable.

[Source hashes](ab6.json) cover the private inputs, responses, scorer outputs, binaries and logs. Weight files matched [Basalt](basalt_models.json) and [GGUF](models.json) records. The public reduction replaces question IDs with one-based test6 ordinals and omits prompts, benchmark content, generated text and code, weights, logs and private scripts. Public files support recounting. Exact text comparisons, request checks and independent regrading require withheld artifacts.
