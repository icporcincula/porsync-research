> Publication note (2026-12-02): compatibility gate and development pilot only, no coding result. The historical protocol remains unfrozen. Stages 1 and 2 have since run; 24 fresh confirmation tasks were authored and self-checked, but the 144-attempt coding confirmation has not run. Historical preparation holds below describe their original session. See README.md for current scope and exclusions.

# E62: HyperStrata on our 16 GB GPU — preparation draft

Date: 2026-12-01. **Unfrozen, unrun. Preparation only.** The shared RTX 5060 Ti is in use. This session must not query the GPU, contact model endpoints, load a model, launch a server, compile CUDA, install dependencies, start WSL, schedule work or stop any process. No automatic execution when the card becomes idle. No publication or push in this preparation task.

## Question and scope

Does HyperStrata improve verified coding throughput on our RTX 5060 Ti 16 GB without a material correctness loss? Does Q4 KV storage help specifically when occupied context consumes enough memory to displace experts?

Extra VRAM is a capacity change, not a speed multiplier. This study cannot establish an 8 GB-to-16 GB scaling law: we have one physical card. A future capped-memory experiment would be an emulation on the same card, not an 8 GB GPU replication. Author-reported laptop speed is background, not our baseline.

## Source review completed without execution

Pinned HyperStrata source: [`43d98a2fd24142f9fe02922136c121e653ed0754`](https://github.com/theacidblack/HyperStrata/tree/43d98a2fd24142f9fe02922136c121e653ed0754). Nine text files were downloaded for static review only; URL, size and SHA-256 records are in [the source manifest](source-manifest.json). Local raw text lives under git-ignored the private source-review archive; no upstream code was executed or vendored into the public package.

Static findings (documentation/code claims, not local hardware evidence):

- [README](https://github.com/theacidblack/HyperStrata/blob/43d98a2fd24142f9fe02922136c121e653ed0754/README.md): Qwen3.6-35B-A3B and Flint tested on an 8 GB laptop; CUDA architecture 120 is a build target, not validation of our card.
- [`src/poly/main.cpp`](https://github.com/theacidblack/HyperStrata/blob/43d98a2fd24142f9fe02922136c121e653ed0754/src/poly/main.cpp): `--kv q8_0` and `--kv q4_0` exist; default CUDA KV is fp16. Our Q8 arm must be explicit.
- Same file: `--no-draft`, `--tail-skip 0`, `--skip-weight 0` and `--cache-bias 0` provide the proposed untuned controls. **`STRATA_ROUTE_TAIL_SKIP` overrides the CLI after parsing**; later isolated launch environments must clear inherited `STRATA_*` settings and record their allowlist. Do not modify global environment or running services.
- KV grows with conversation by default, borrowing expert-cache memory. Configured maximum context is not occupied context. `--kv-whole` is a separate allocation policy, excluded from the primary comparison.
- Expert profiles persist usage counts between sessions. Primary runs use no persistent profile, a clean process per block and identical warmup policy; hot profiles are a later deployment diagnostic.
- [Launcher example](https://github.com/theacidblack/HyperStrata/blob/43d98a2fd24142f9fe02922136c121e653ed0754/docs/LAUNCHERS.md) uses expert skipping and drafting. Its speed cannot be attributed to Q4 KV alone. The fork's README identifies an older PolyStrata base; current upstream is not an interchangeable control.

Model/GGUF repository, filename, license, hash and tokenizer/template remain **unselected**. Preferred family is the documented Qwen3.6-35B-A3B with a single Q4_K_M GGUF supported by all arms. Never silently replace it with a different quantization or model. No weights were downloaded or scanned/hashed on the busy machine.

## Arms

| Arm | Engine | KV | Primary policy |
| --- | --- | --- | --- |
| A | pinned llama.cpp, exact build TBD | Q8 K and V where supported | no speculative draft, no expert pruning |
| B | pinned HyperStrata | explicit q8_0 | no draft, no skipping, no router cache bias |
| C | same HyperStrata build | explicit q4_0 | identical to B except KV format |

**C vs B isolates the KV-format intervention within one engine**, including any expert-residency benefit induced by its smaller cache. A vs B/C measures serving-stack behavior on identical weights; kernels, CPU/GPU placement, allocation and runtime scheduling are part of that contrast. It is not a pure kernel comparison. If equivalent reasoning, prompt/template, tool transport or KV precision cannot be established, mark that contrast `not_comparable` before scored collection.

Keep six CPU threads, one request/slot, temperature zero, fixed seed, no shared prefix/session cache and a fixed reasoning/output policy. Pin every command, sampler, build, model, template and harness hash before freeze. The JSON [arm matrix](plan.json) is a planning specification, **not executable server configuration**; it intentionally contains null pins and no executable or model path. Tuned skipping/MTP is excluded; it needs a separately frozen arm and its own quality comparison.

## Staged execution, later only

1. **Compatibility gate:** after explicit GPU release and run authorization, inventory tools and available RAM/VRAM, acquire the selected model/runtime in isolated paths, build SM120 with bounded CPU concurrency, inspect actual `--help`, then load and test one plain response and one tool call per arm. Verify reported effective flags, prompt IDs where accessible, template, reasoning behavior, no silent KV fallback, expert residency and resource-monitor heartbeat. Keep logs of failures. No scored results if this fails.
2. **Development context pilot:** three arms x three context cells x six deterministic synthetic retrieval probes x two repeats = 108 planned attempts. Cells: configured 8,192 / 32,768 / 131,072, target occupied input 4,096 / 24,576 / 114,688 tokens. These are targets, not current tokenizer measurements. Author a fresh seeded key/value corpus and exact-answer oracle, positions spread across the input. A separate tokenizer-only preparation step must render/freeze identical prompt bytes and actual per-arm token counts within 1% before collection; padding is content, not merely reserving a larger context. Same corpus per paired cell, fresh sessions and neutral unscored warmup. Output cap 512; 300 s per-request cap. Synthetic retrieval is a compatibility/quality sentinel, not coding evidence. Stop development collection on resource failure; report missing/censored cells.
3. **Fresh coding confirmation:** conditional on compatibility and a complete development pilot with no unresolved correctness/transport issue. Author and independently verify 24 fresh repository tasks (8 new-script, 8 single-file, 8 multi-file), disjoint from prior sealed/development cohorts. Oracle passes, no-op fails and an intentionally wrong patch fails, deterministic on two CPU runs. Seal prompts/tests before model requests; do not expose hidden tests through the harness. Same frozen Patchsmith harness, no frontier fallback; 3 arms x 24 tasks x 2 repeats = 144 attempts, configured 32K with a frozen input budget and a common effective reasoning policy, 8,192 output tokens per turn, 1,200 s total attempt cap. A harness/tokenizer dry run and scorer boundary check are prerequisites. Tasks and scorer are **not yet authored**; no confirmatory schedule is generated now.

Use all six arm permutations across six-item blocks and reverse each permutation for repeat 2. The offline plan emits the development schedule only. This counterbalances arm order; timing is still subject to host/file-cache state. Report cold-load time separately; do not flush OS caches or include launch time asymmetrically. Keep all attempt failures in scored time, and all setup/warmup/interruption time in a separate campaign ledger. No replacement attempts, adaptive quant/context changes or automatic restarts; amendments precede affected data.

Time ceilings, not estimates: 108 x 300 s = 9 request-hours for the complete development matrix; 144 x 1,200 s = 48 attempt-hours for confirmation, excluding setup. Start with compatibility and a separately budgeted pilot slice; freeze any reduced schedule before requests. No full-matrix time budget has been authorized.

## Measurements and proposed interpretation

Record per attempt: unique schedule key, stage/cell/repeat/arm/order, prompt hash, actual input/output tokens, TTFT, prefill and decode durations/rates (with engine counter definitions), total elapsed time, completion/timeout/error reason, exact sentinel or hidden-test result, tool/parse errors, reasoning and truncation counts, dedicated/shared VRAM peak, available host RAM minimum, paging baseline/during-run rate and sampled expert residency/cache-hit/transfer counters if exposed. Unsupported counters remain null, not zero. Save raw logs privately. Never equate configured context to processed tokens or engine decode rate to end-to-end useful throughput.

Primary coding endpoint: verified tasks/hour = 3,600 x passed attempts / sum of elapsed seconds **including failed attempts**. Accuracy difference and throughput ratios use paired task-cluster bootstrap, retaining both repeats together (10,000 resamples, seed 6262). Report C/B and B/A as separate prespecified contrasts; report C/A descriptively. Report context cells separately, never pool synthetic retrieval with coding. No superiority claim from overlapping point estimates, and zero-pass controls make throughput ratios undefined. With 24 tasks a narrow noninferiority claim may remain unresolved.

Proposed confirmation rule (not frozen): `promising` only if paired throughput-ratio 95% lower bound >1.10 and accuracy-difference 95% lower bound >=-0.05. `accuracy_regression` if the accuracy upper bound is <-0.05; otherwise `inconclusive`. Missing or censored planned attempts => `incomplete`, no confirmatory decision. Q4 has a useful capacity result if it completes a prespecified occupied-context cell that Q8 cannot fit under identical resource rules; do not call this a speed ratio. The prepared tool validates accounting but does not implement confirmation inference or assign these decisions yet.

## Resource ownership and stop rules for a future run

Only proceed after the user releases the shared card; never infer permission from an idle reading. A separate run instruction is needed. At that point require at least 4 GiB available host RAM to load, monitor host available RAM, paging and dedicated/shared GPU memory every second, and retain at least 1 GiB dedicated VRAM reserve for desktop/peaks. Same reserve budget across arms; auto placement is recorded, not assumed equal. Stop **owned** work below 2 GiB available RAM, on OOM, unexpected other workload, stale monitor >5 s, sustained paging >2,560 pages/s for 30 s above a recorded baseline, or sustained shared-GPU-memory spill. Validate Windows counter units and shared-memory baseline before freeze. Retain censored elapsed time; no WSL restart, global environment edit or other-process termination. Thresholds are conservative draft choices, not validated capacity guarantees.

## Prepared now and outstanding

Prepared: static source pins; draft protocol/matrix; deterministic development schedule; result-row schema/accounting checker; CPU-only negative-control tests; local selected public-evidence draft with hashes. No GPU query, runtime probing, endpoint call, compiler, package install, weight download, service change or job scheduling is part of these tools.

Outstanding before execution: select/license/hash weights; pin llama.cpp and the harness; establish template/transport/reasoning parity; build/load/SM120 verification; tokenize and seal development probes; author/verify/seal fresh coding tasks; implement/test runner, monitor and paired analyzer; freeze configuration and thresholds; explicit GPU handoff/run authorization. Nothing in this draft changes E61 or E39. E39 outstanding follow-ups remain unresolved; no router/default change.

Public record: selected preparation artifacts are staged locally in the historical private preparation checkout only, with no results. Existing unrelated public drafts are preserved. This task authorizes setup, not release; no commit/push, website article or public-availability claim. Before eventual publication reconcile against current public main, verify the selected package and complete-manifest disposition, publish reviewed artifacts, verify anonymous hashes and report both repository commit IDs. Do not mirror private history or release upstream source/model files.

Offline commands (standard library, no network or GPU):

```text
python -B scripts/e62_offline.py check
python -B scripts/e62_offline.py schedule --out tmp/e62/development-schedule.json
python -B -m unittest discover -s scripts -p test_e62_offline.py
```
