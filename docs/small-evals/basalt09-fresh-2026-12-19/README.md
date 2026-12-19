# Fresh Basalt v0.9.0 comparison: paused at startup

19 December 2026. **Zero generations and zero scores. No comparison result.** The new Gemma/Qwen run was isolated from the stopped 488-attempt v0.7.0 study and its selected diagnostic pilots. The requested design is 175 identical LiveCodeBench v6 problems, three seeded attempts per problem per model, with a scored first-repeat review before the remaining repeats.

The first Gemma startup failed: its model-specific engine rejected `--adapt-swaps`. The owned server and queue exited; a fresh STOP guard remains present. There was no forward generation progress, no effective Gemma thinking-budget measurement and no judge run. Qwen did not launch in this fresh study. The earlier Qwen pilot is separate evidence and does not validate Gemma.

The rejected freeze also incorrectly described `--expert-cache` as MiB. The engine help defines it as a count of expert blobs. The proposed Gemma count 6000 exceeds its documented 30 x 128 experts and is not a validated setting. The prior Qwen setting 7000 remains a count. The original private freeze is preserved by hash, not silently corrected or presented as a runnable protocol. Generic engine help lists flags that this Gemma path rejects; the model-specific compatibility check must precede any replacement freeze.

Gemma's template has a thinking switch rather than effort levels. The common server code supports an answer reserve, but that alone does not verify an effective budget on this model. The requested 40960 context, 32768 output cap, high thinking, 8192 answer room, omitted reasoning_budget_tokens, serial reproducible decoding and disabled drafting remain design requirements. Supported expert placement controls and Gemma cache sizing remain unresolved. No equivalence of model-specific runtime controls is claimed.

Resume requires user authorization after a corrected, model-specific protocol is prepared. No automatic restart or ETA follow-up was scheduled for this paused run. E80 stays stopped. No website, LinkedIn or PR actions. Existing E39 follow-ups remain unresolved.

## Available evidence

[Reduced startup record](startup.json) contains reviewed configuration, zero counts, limits and original hashes. [Offline check](analyze.py) verifies the zero-observation accounting. No raw benchmark data, question IDs, solutions, generations, private code, logs or weights are released. This release supports operational accounting, not independent inference reproduction or scoring. This is a failed launch, not a model-quality result.
