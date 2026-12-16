# Qwen4 35B A3B versus Gemma 4 E4B on 16 GB

2026-12-17 - Results added [below](#results-december-17-2026). The protocol text is unchanged from commit 8819f2b.

Protocol recorded December 16, 2026. Weights requested. No new generations or scores yet.

The comparison that prompted this test reports 21/44 in prose and 22/46 in the graphic. Neither gives problem IDs. We will use every problem added in release v6, keeping the [October E20 method](README.md#method-and-limits) and the same 175 questions. This is an independent test on an RTX 5060 Ti. No claim of matching the Mac's memory use, subset or software.

[Selected files and upstream hashes](models.json) pin LM Studio Community Gemma 4 E4B IT Q4_K_M (5.34 GB) and Unsloth Qwen4 35B A3B UD-IQ2_XXS (23.40 GB across two shards). The source says IQ2_XXS and shows 23.14 GB. The dynamic mix may differ. Confirm local hashes before generation and record any changes before scoring.

Run Gemma then Qwen, one server at a time, same llama.cpp build, 32,768 context, one slot, flash attention, CPU placement of Qwen's per-layer token embeddings. Keep native model templates and record reasoning settings. One Python attempt per ID at temperature 0.2 and an 8,192 token cap, no tools or repair. Preserve timeouts, empty answers and truncations. Stop on infrastructure failure and report partial coverage. Judge offline using the E20 scorer in an isolated Linux container.

Report passes overall and by difficulty, both, each alone and neither, generation wall time, median decode tokens/s, disk bytes and model buffer placement from logs. Separate any speed measurement at a fixed prompt length from benchmark throughput. Either-pass coverage assumes perfect selection. This design cannot isolate quantization effects or establish that a router works.

## Results, December 17, 2026

Gemma 4 E4B Q4_K_M passed 78/175. Qwen4 35B A3B UD-IQ2_XXS passed 70/175. Both generations completed all 175 problems with no request errors and no empty extractions.

| Model | Easy | Medium | Hard | Total |
|---|---:|---:|---:|---:|
| Gemma 4 E4B Q4_K_M | 39/43 | 25/52 | 14/80 | 78/175 |
| Qwen4 35B A3B UD-IQ2_XXS | 39/43 | 24/52 | 7/80 | 70/175 |

| Difficulty | Gemma only | Both | Qwen only | Neither | Either |
|---|---:|---:|---:|---:|---:|
| Easy | 2 | 37 | 2 | 2 | 41/43 |
| Medium | 8 | 17 | 7 | 20 | 32/52 |
| Hard | 10 | 4 | 3 | 63 | 17/80 |
| All | 20 | 58 | 12 | 85 | 90/175 |

The models disagreed on 32 problems. An exact two-sided McNemar test gives p = 0.215, so one draw per model does not establish a difference. The hard gap (14 against 7) is where they separate. The either column assumes perfect selection, which we did not test.

**Truncation.** Qwen hit the 8,192 token cap on 50 problems (37 hard, 13 medium) and Gemma on 8 (7 hard, 1 medium). With reasoning off, Qwen often reasoned in code comments or in prose after a first code block, and some capped answers ended in repeated text. 43 Qwen answers ended inside an unclosed code fence and none passed. Two capped Qwen answers passed because a complete block came before the cap. No capped Gemma answer passed. One of Qwen's 37 capped hard answers passed. Of its 73 hard misses, 36 reached the cap and 37 stopped earlier. The cap alone cannot tell us why an answer failed. A larger cap or reasoning on might change Qwen's result. This run does not test either.

**Time and throughput.** Generation took 1.77 hours for Gemma and 1.53 hours for Qwen. Qwen wrote fewer tokens: median 544 per answer against 3,573, and 508,159 in total against 628,373. Median decode was 99.4 tokens/s for Gemma and 94.2 for Qwen, per request, with prompt and output lengths varying. This is benchmark throughput, not a fixed-length speed test. We made no fixed-length measurement.

**Memory and placement.** Files on disk: 5,335,291,936 bytes for Gemma and 23,396,782,368 for Qwen. The generation logs did not record buffer placement at default verbosity. A load-only start on December 17, using the same binary and arguments plus `-lv 4` and no requests, reported all layers on the GPU for both models. Gemma used 2,868 MiB of CUDA model buffer, 2,730 MiB mapped on the CPU and 552 MiB of KV cache. For Qwen, 10,579 MiB was on CUDA, the 10,987 MiB per-layer token embedding table was mapped on the CPU as specified, 273 MiB was otherwise mapped on the CPU and 800 MiB of KV cache was on CUDA. The loader skipped Qwen's unused next-token-prediction layer. One-minute samples during generation peaked at 4,021 MiB (Gemma) and 12,097 MiB (Qwen) of GPU memory. The lowest free system RAM was 10.53 and 5.31 GiB respectively. Qwen therefore ran on 16 GB of VRAM only because about 11 GiB of embeddings stayed in system RAM.

**Settings to note.** Both servers ran llama.cpp e339c7d with native Jinja templates and `--reasoning off`, as in the October E20 runs. Requests set temperature 0.2 only. This build takes top_k and top_p defaults from each file's metadata, so Gemma sampled with top_k 64 and Qwen with top_k 20, both with top_p 0.95. The October runs used a different llama.cpp release (b11753), so the README table is not a same-build comparison. Completion token counts are consistent with the visible text (about three characters per token), so no hidden reasoning was apparent.

**Against the original claim.** The source reports 21/44 in text and 22/46 in its graphic, without IDs, on a Mac with different software. Our 175-problem denominator, hardware, quantization mix and settings all differ, so these counts cannot confirm or refute it.

**Scoring.** The offline LiveCodeBench scorer ran in a Docker container with no network, a read-only root, all capabilities dropped and an 8 GB memory limit, after a passing control. Both runs exited cleanly.

## Check the results

[Per-problem rows](faceoff_rows.csv) use the same ordinals as [verdicts.csv](verdicts.csv). They hold difficulty, pass, finish reason, a code-present flag, token counts, wall time and decode rate for each model. Run `python faceoff_analysis.py faceoff_rows.csv` with the standard library to reproduce scores, overlap, the paired test, cap counts and generation summaries. The unfinished-fence count comes from checking for an odd number of triple-backtick markers in private answers. That check, comments about the output text and memory measurements cannot be reproduced from the CSV. [Provenance](faceoff_provenance.json) lists settings, placement, memory samples and hashes of the private inputs, outputs, logs and drivers. Problem text, IDs, generated code, logs, weights and the private reducer and drivers are withheld.
