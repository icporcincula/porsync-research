> Selected historical record, prepared 2026-12-08. E66 is stopped at 224/256 Stage B rows. All 128 recorded Patchsmith rows used the base harness, not v5. No comparative claim. Historical prospective/authorization statements describe their original date; they do not authorize new work. See [current status](README.md).

# E66 - FreeHand versus a structured harness on local GPU models

Created 2026-12-03. Status: **prospective protocol draft; unfrozen, unrun, unscheduled**. Scope: documentation only. No new installs, downloads, builds, GPU/server access, inference, scheduling or publication are authorized by this draft. Earlier session preparation installed upstream FreeHand in a separate WSL environment and checked CLI startup offline; that is setup history, not model compatibility or evaluation evidence. No E66 model trial has run. E65 and E39 outstanding follow-ups remain separate; no router/default change.

Update 2026-12-03: Stage A compatibility ran on both models ([record](stage-a-compatibility.md), development only). The user chose to keep both models in Stage B. Stage B freeze preparation is in the private freeze-plan draft; task authoring remained pending at that date. Still unfrozen and unrun.

## Question

Does FreeHand's model-directed shell and editable context preserve verified coding success while reducing total work relative to Patchsmith on models that fit an RTX 5060 Ti 16 GB? Does the harness effect differ between two local models?

The primary study compares deployable harness packages within each model. It does not isolate prompt length, prove that fewer tools are inherently better, or reproduce the paper's frontier-model findings. A local-model result can challenge a proposed extension of the paper to small models without contradicting its reported frontier results.

## Source record and motivation

- [Microsoft FreeHand repository](https://github.com/microsoft/FreeHand), reviewed 2026-12-03. Reviewed source pin: `890235e3245e0ce34ab41c42e99431d48497c266`; freeze and hash the actual evaluated revision before execution. Upstream uses the spelling Freehand in its documentation.
- [Zeng et al., Freehand: The Bitter Lesson Comes to Agent Harnesses, arXiv:2612.02442v1](https://arxiv.org/html/2612.02442v1), dated 2026-12-01. The authors report frontier-model gains and a reversal with lower-tier models. Their mechanism includes execution control, editable memory and resource feedback, not merely fewer prompt tokens. These are upstream findings, not local results.
- [Configuration](https://github.com/microsoft/FreeHand/blob/890235e3245e0ce34ab41c42e99431d48497c266/docs/config.md) and [usage](https://github.com/microsoft/FreeHand/blob/890235e3245e0ce34ab41c42e99431d48497c266/docs/usage.md): an OpenAI-compatible Chat Completions path exists; actual native tool calls and continuation on our server remain unverified. Linux under WSL2 is supported; native Windows is not the proposed route.
- Historical E59 found no model use of its context API and a harness-elision/loop-detector interaction. E66 must log actual context edits and avoid interpreting an unused mechanism as effective memory management. E44/E54/E57/E59 provide motivation only; their exposed tasks and scores are not matched controls.

No upstream code, paper figures or model weights are selected for public redistribution. Review pinned upstream licenses and model terms before acquisition or release.

## Arms and candidate models

A: frozen production-representative Patchsmith local-only configuration, including its normal tools, context policy and loop handling. Disable frontier escalation and cross-task memory. Pin the exact implementation commit and policy; the name alone is not a reproducible baseline.

B: pinned FreeHand headless runtime with its upstream shell tool, model-managed context and resource feedback. Disable optional automatic compaction, progress reminders, suggestion calls, MCP and user/project skills or extra instruction files. Record the complete effective prompt and tool schema. Preserve the descriptive runtime prompt; do not add planning, tool-use tutorials or compaction advice to improve scored outcomes.

Candidate models: Bonsai 2.5 27B and Inkling 2 Mini, using existing 16 GB-compatible quantizations if their exact artifacts and settings can be verified. These are candidates, not confirmed available models. Pin upstream revisions, filenames, SHA-256, tokenizer, chat template, runtime build and reasoning controls independently. Do not introduce Ora quantization changes into E66; E65 studies that question separately.

Both harnesses for a given model must use the same model/server, rendered chat template, sampler, reasoning policy, context capacity and maximum completion allowance. Across models, report artifact and template differences explicitly. The two models need not have equal parameter counts, and their names or previous study results do not establish a capability ordering. If one fails compatibility, a one-model package comparison remains possible only after revising and freezing the scope; no capability-trend conclusion then follows.

## Stage A - compatibility and development only

After separate execution authorization and exclusive GPU ownership, run a small disjoint development pool. Check model loading, coherent output, native shell/function call, tool-result continuation, multiple tool turns, a repository edit and clean termination through each harness. Exercise FreeHand's actual transcript-editing protocol and verify that subsequent requests reflect the changed context. Log whether the model chooses to edit context unprompted separately from a forced protocol probe. Verify that malformed calls, empty turns, reasoning fields and finish reasons are preserved and classified.

Use a common starting target of 32,768 context tokens, one server slot, full GPU placement where both models support it, no speculative decoding/MTP and no CPU expert offload. Set KV types and sampling from the verified model recommendations, then match within each model. If a model requires a smaller context or hybrid placement, revise the deployment scope before freeze and report it; do not silently change one harness arm. Measure peak VRAM and retain desktop headroom. Do not stop unrelated services.

Inspect actual wire requests: template rendering, tool schema, effort/thinking controls, context-window metadata, completion limits, token usage and retry behavior. FreeHand's context/cost meter must reflect the local endpoint rather than an unrelated cloud model's defaults. Report local dollar cost as unavailable unless an explicit energy or amortization model is declared; zero API billing is not zero compute cost. Document missing usage fields. Do not compare approximate counts from one arm against exact counts from the other as if identical.

No hidden compatibility shim, text-to-tool repair or extra retry policy may be added for one arm. If a required adapter is necessary, freeze it as a separately named adapted arm before fresh collection. Native incompatibility remains an explicit outcome, not a zero coding score or proof that model-directed harnesses fail conceptually.

Use development observations to settle caps, feasible collection time and task difficulty. If context never becomes pressured, retain the ordinary coding comparison but mark memory-management efficacy untested. Do not pad the system prompt to force a memory result; any long-context follow-up needs a natural workload and a separate freeze.

## Stage B - fresh paired coding study

Proposed matrix: **32 fresh tasks x 2 attempts x 2 harnesses x 2 models = 256 attempts**. Balance eight tasks each across bounded bug fixes, small features, multi-file changes and refactors. This is a modest exploratory study, not a powered demonstration of a capability crossover. Use development-only precision simulations to assess the proposed margin before freeze; if inadequate, enlarge prospectively or accept inconclusive results. Do not add tasks after viewing outcomes.

Tasks must use original, non-sensitive repositories and independent contracts. Exclude prior exposed evaluation pools and development probes. For each task, check offline that no-op fails, oracle passes and plausible wrong patches fail. Keep scorer, references and hidden tests outside the agent's accessible filesystem. Hash fixtures and scorer before collection. Group tasks sharing a repository or source into families for analysis.

Use a fresh disposable container or VM workspace per attempt, with equal shell commands, dependencies, CPU/RAM limits and network policy across arms. FreeHand has no internal sandbox or approval prompts; the host supplies isolation. Mount only task files and required runtime material, with no personal directories, credentials, hidden tests or reference solutions. A working directory alone is not isolation. Provide the same user task and project documentation, without importing this monorepo's AGENTS.md or personal skills. Record unavoidable harness-specific environment metadata.

Proposed common outer caps: 1,200 seconds per attempt, 65,536 aggregate generated tokens including reasoning, and 8,192 generated tokens per request. Freeze enforceable caps and token accounting after development. Enforce the same overall budget outside both harnesses. FreeHand retains its own command timeout choices within the remaining outer budget; do not impose Patchsmith's individual-command policy on it. Preserve each package's internal stop/retry decisions and report them. Hidden tests run once after the final patch; no scorer feedback drives repair. No human steering or escalation.

Counterbalance AB/BA harness order within model/task/repeat and alternate model blocks. Serialize GPU use. Reset files, conversations, memory, server slots and reusable prompt/KV caches between attempts. Declare identical warm-up within each model. Record model load/warm-up separately from task time; report both steady-state and load-inclusive throughput. Freeze seeds where supported without claiming deterministic CUDA execution.

Success means the final patch passes the protected independent scorer and scope checks. Preserve model timeouts, stalls, empty turns, malformed calls, refusals, tool errors and failed tests as valid failures. Scorer tampering is a failure. Infrastructure invalidation follows frozen arm-independent rules, retains the original row and resource cost, and reruns the paired block if required. Never selectively retry a model failure. Record planned, started, completed, interrupted, invalid and excluded attempts. Proposed collection ceiling: 72 wall-clock hours, revised prospectively using development timing. An incomplete matrix cannot yield a positive confirmatory decision.

## Outcomes and analysis

Primary quality: FreeHand minus Patchsmith verified attempt success, averaged over repeats within task and reported separately for each model. Primary efficiency: verified successes divided by total valid attempt wall time, including failures, tool execution and harness overhead. Include independent scoring time in end-to-end throughput and report it separately. Save per-attempt timings, inference tokens, finish reasons, calls/turns, final patch hash, scorer verdict, peak GPU use and host RAM. Preserve raw events privately and publish only reviewed selected artifacts.

Report a 95% paired bootstrap interval with 10,000 resamples and a frozen seed, clustering related tasks by source family and retaining all arms/repeats within a resample. Resample success and time jointly for throughput ratios. Publish cluster counts and incomplete-cell handling. Too few independent families or wide intervals prevent strong claims. Report both models and all declared endpoints; do not select the most favorable cell.

Proposed practical quality margin: 10 percentage points. A per-model `efficiency_candidate` requires a complete valid matrix, a lower 95% bound on the success difference above -0.10, throughput point ratio at least 1.15 and lower 95% ratio bound above 1.0. A success-difference upper bound below -0.10 is `quality_regression`; other unresolved contrasts are `inconclusive`. A favorable point estimate alone does not pass. These are prospective screening thresholds, not automatic production promotion or evidence of equivalence.

Secondary mechanism observations: static prompt/schema tokens, total input/output tokens, command count, tool-error/stall rates, context peaks, actual transcript edits, material removed and evidence retained. Attribute a memory benefit only when the mechanism was exercised and relevant evidence survives; an unedited successful run says nothing about context management. A shorter-prompt package win does not isolate its cause. A controlled within-FreeHand ablation would be a separate study.

Exploratory interaction: difference between the two models' harness effects, with a paired family-level interval. Call it a model-by-harness interaction. To argue that greater capability changes the preferred harness, establish model ordering on a separate disjoint, harness-neutral coding calibration before freeze and acknowledge its uncertainty. Two quantized local models cannot establish a general scaling law or frontier crossover; if ordering is ambiguous, make no directional capability claim. No frontier API arm is included.

## Freeze and release handoff

Before execution: settle models/artifacts, server build, harness commits/configuration, isolation, ownership, sampler/reasoning/template parity, context/meter correctness, common enforced caps, fresh task/scorer hashes, independent family count, precision, order/seed, invalidation, analyzer and collection ceiling. Build and validate any analyzer offline on ties, failures, missing cells and zero-success arms. This document creates no executable runner or GO record.

Selected public preparation now contains redacted historical records and aggregate collection counts only. Private authoring material and run artifacts are withheld. No inference reproduction or independent rescoring is possible from this package. No new collection, scheduling, server actions or publication are authorized by this record.
