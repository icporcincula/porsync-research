# Same score, different solutions

December 19 follow-up. [Scored Qwen4 pilot](pilot09.md). Qwen4 returned code on all six selected prompts and passed three, including one of three prior truncations. One earlier pass was lost.

December 19 follow-up. [Basalt v0.9.0 replay and speed](basalt09.md). On six prompts, reproducible mode with swaps off and a fixed expert cache matched 24/24 restart comparisons at about 16% lower median decode speed than default scheduling.

December 19 follow-up. [Answer reserve and replay](replay.md). The 8,192-token answer reserve was verified. With reproducible mode and expert swaps disabled, all 12 short repeat pairs and 18 restart comparisons matched across six prompts.

2026-12-19 - [Qwen4 diagnostic](ab6.md). The paired run stopped at 488/1,050. Qwen returned no code on 94/313 attempts. Six selected problems tested separately. No full comparison score.

2026-12-17 · [Gemma 4 26B A4B versus Qwen4 35B A3B on Basalt, reasoning on: protocol](basalt-reasoning.md). Original protocol. See the December 19 update above.

2026-12-17 - [Qwen4 35B A3B versus Gemma 4 E4B results](faceoff.md#results-december-17-2026): Gemma 4 E4B 78/175, Qwen4 35B A3B UD-IQ2_XXS 70/175 on the same 175 problems, one attempt each. Run with a different llama.cpp build from the table below.

On the 52 medium problems, Gemma 4 12B and GPT-OSS 20B each solved 35. They shared 28 passes. Each solved seven that the other missed.

This December 16, 2026 analysis pairs saved October E20 verdicts by question ID. It covers the **175 additions in LiveCodeBench release v6** (`test6.jsonl`, January 4 to April 6, 2025, 112 AtCoder and 63 LeetCode). It is a retrospective comparison of the two highest scoring models in this run. No new generation or judging took place.

| Difficulty | Gemma only | Both | GPT-OSS only | Neither | Either |
|---|---:|---:|---:|---:|---:|
| Easy | 1 | 42 | 0 | 0 | 43/43 |
| Medium | 7 | 28 | 7 | 10 | 42/52 |
| Hard | 15 | 9 | 10 | 46 | 34/80 |
| All | 23 | 79 | 17 | 56 | 119/175 |

Picking the correct answer whenever either passed would add 17 solves over Gemma alone. That requires knowing which output passes. We did not test a selector. An equal-cost comparison would also give each model two attempts alone. Sampling alone can change the set of passes. For example, the first two Bolt runs shared 47 passes out of 51 and 57 respectively.

## All completed runs

| CSV column | Local GGUF configuration | Easy | Medium | Hard | Total |
|---|---|---:|---:|---:|---:|
| gemma4_12b | Gemma 4 12B IT Q4_K_M | 43 | 35 | 24 | 102 |
| gptoss20b | GPT-OSS 20B MXFP4 | 42 | 35 | 19 | 96 |
| ref9b | Qwen3.5 9B Q4_K_M | 40 | 22 | 9 | 71 |
| qwen3coder30b | Qwen3-Coder 30B A3B Instruct UD-Q2_K_XL | 39 | 13 | 7 | 59 |
| bolt, bolt_r2, bolt_r3 | Nemotron 3.5 Bolt 74B A9B REAP50 IQ2_XXS | 38/38/40 | 12/15/14 | 1/4/2 | 51/57/56 |
| mellum2 | Mellum2 12B A2.5B Instruct Q4_K_M | 37 | 12 | 1 | 50 |

Gemma and Qwen3.5 shared 63 solves, with 39 Gemma-only and 8 Qwen-only. On hard problems the split was 18 Gemma-only, 6 shared and 3 Qwen-only. Qwen4 35B and Gemma 4 E4B were absent. No direct comparison to a different subset, computer or quantization is justified.

## Method and limits

RTX 5060 Ti 16 GB, llama.cpp, one Python answer per problem per run, temperature 0.2, 8,192 output tokens. A fixed prompt requested one fenced program using stdin/stdout or the supplied starter code. The extractor preferred the last complete fenced block and allowed unfinished fences. [LiveCodeBench codegen_metrics](https://github.com/LiveCodeBench/LiveCodeBench/tree/28fef95ea8c9f7a547c8329f2cd3d32b92c1fa24) ran in Linux with k=1 and timeout=6 on [code_generation_lite](https://huggingface.co/datasets/livecodebench/code_generation_lite) revision 0fe84c3. All tests had to pass.

The cap truncated 51 Gemma and 43 GPT-OSS answers. GPT-OSS had 40 rows without code and Qwen3.5 had 37. Failures remain in the denominator, including four Mellum request timeouts. Devstral Small 2 stopped for runtime at 140/175 and was never scored. Only Bolt had repeats. A single draw cannot establish stable specialization, a ranking across settings or training-data independence.

## Check the arithmetic

[Verdicts](verdicts.csv) contain one row per problem in file order, with IDs replaced by sequential numbers and one binary pass per run. [Source hashes](sources.json) identify private inputs. Problem text, test data, generated code, logs, model weights and private drivers are excluded. Reproduction covers counts and intersections only.

Run `sqlite3 :memory: < overlap.sql` from this directory with the SQLite CLI.
