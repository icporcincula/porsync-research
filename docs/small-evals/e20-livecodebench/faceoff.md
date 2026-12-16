# Qwen4 35B A3B versus Gemma 4 E4B on 16 GB

Protocol recorded December 16, 2026. Weights requested. No new generations or scores yet.

The comparison that prompted this test reports 21/44 in prose and 22/46 in the graphic. Neither gives problem IDs. We will use every problem added in release v6, keeping the [October E20 method](README.md#method-and-limits) and the same 175 questions. This is an independent test on an RTX 5060 Ti. No claim of matching the Mac's memory use, subset or software.

[Selected files and upstream hashes](models.json) pin LM Studio Community Gemma 4 E4B IT Q4_K_M (5.34 GB) and Unsloth Qwen4 35B A3B UD-IQ2_XXS (23.40 GB across two shards). The source says IQ2_XXS and shows 23.14 GB. The dynamic mix may differ. Confirm local hashes before generation and record any changes before scoring.

Run Gemma then Qwen, one server at a time, same llama.cpp build, 32,768 context, one slot, flash attention, CPU placement of Qwen's per-layer token embeddings. Keep native model templates and record reasoning settings. One Python attempt per ID at temperature 0.2 and an 8,192 token cap, no tools or repair. Preserve timeouts, empty answers and truncations. Stop on infrastructure failure and report partial coverage. Judge offline using the E20 scorer in an isolated Linux container.

Report passes overall and by difficulty, both, each alone and neither, generation wall time, median decode tokens/s, disk bytes and model buffer placement from logs. Separate any speed measurement at a fixed prompt length from benchmark throughput. Either-pass coverage assumes perfect selection. This design cannot isolate quantization effects or establish that a router works.
