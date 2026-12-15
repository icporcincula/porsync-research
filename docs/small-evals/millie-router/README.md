# Millie lookahead in Basalt on a 16 GB RTX 5060 Ti

2026-12-15. Exploratory diagnostic, closed without adoption. This correction uses the same ten runs. No new inference.

We added the [Millie Qwen4](https://huggingface.co/llmsforall/Millie-Qwen4-35B-A3B-Q4/tree/c429d2c0) rank-8 correction to [Basalt v0.7.0](https://github.com/jesdga95/basalt/tree/bf55f01d0fcaa512f683524e24eaae744f4209d8)'s CPU prediction weights before Q4 quantization. Both arms used the same instrumented binary. Stock omitted the adapter. Both used the preceding layer's feed-forward input to nominate one RAM expert for CPU cache warming. Qwen4-35B-A3B NVFP4 retained its native inference gate and GPU placement policy. This tests a shared-input variant. It skips Millie's static seeds and destination-layer hyperconnection read.

Standalone Windows runs used a Ryzen 5 7500F, int8 KV, 8,192 context, direct PLE reads and 6,000 expert slots occupying 9.89 GiB. The original report misread the slot count as MiB.

| Coding prompt | Stock tokens/s | Learned tokens/s | Change |
|---|---:|---:|---:|
| Python cache | 58.09 | 58.17 | +0.14% |
| Go workers | 58.53 | 58.74 | +0.36% |
| TypeScript CSV | 65.14 | 65.06 | -0.12% |
| Python shortest path | 57.21 | 57.31 | +0.18% |

One 512-token run per arm per prompt, alternating the starting arm. All four token sequences matched within pairs. The median paired change was +0.156%. The timed logs report 96.99–98.08% expert-cache hits and only 0.5–2.5% draft acceptance with maximum verification width eight. The earlier 92% figure does not describe these timed runs. No repeat-based noise estimate, coding quality score, live endpoint comparison or bottleneck attribution is available.

Two separate 128-token prompts (Rust merge and Python directory diff) scored both predictors synchronously on identical rows. The runner requested `--spec 2 --prefill 512`. Logs report maximum width four. A match means the nomination appeared among routed IDs anywhere in the next layer's verification window, including speculative rows. It does not establish a completed cache load or a useful accepted-token prediction.

The first audit took 128 rounds. The second took 127 with one accepted draft. Each round yields 39 adjacent-layer opportunities. The original token-based assertion failed on the second audit. All 9,945 opportunities reconcile against the logs and both runs are retained. The adapter matched 3,241 (32.59%) versus 3,121 (31.38%) for stock. Learned-only counts were 190 and 213 versus 154 and 129 stock-only. These observations cluster within two prompts. The earlier independent-transition significance claim is withdrawn.

Keep the existing service. No practical speed benefit was demonstrated here. Reopen for a deployment decision only with repeated, paired runs under representative serving and draft settings, or a materially different memory workload.

Run `python -B analyze.py` beside [metrics.json](metrics.json) to check the arithmetic. See [provenance](PROVENANCE.json) for scope. The initial unsupported configuration produced no measurements. Raw logs, token streams, model files, traces, private runner and third-party code are excluded. Independent regeneration and regrading are outside this release.