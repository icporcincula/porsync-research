# Basalt v0.9.0 closeout: two paired repeats, Gemma R3 supplementary

## Current — 21 December 2026

**875 saved and scored, comparison permanently closed.** The first two repeats form the descriptive comparison: 175 paired problems, 700 attempts. Gemma 4 26B A4B passed **274/350 (78.29%)**, Qwen4 35B A3B **210/350 (60.00%)**, difference **18.29 percentage points**. Repeat scores: Gemma 136/175 and 138/175; Qwen 102/175 and 108/175. Easy totals 86/86 vs 82/86; medium 92/104 vs 73/104; hard 96/160 vs 55/160.

The planned three-pair study was shortened by the owner after seeing results, to regain usable RAM while coding. This is a post-results decision, not the original stopping rule. Gemma R3 was already running and finished at **134/175 (76.57%)**, easy43/43, medium43/52, hard48/80. It is supplementary only; no unbalanced three-versus-two inference. Qwen R3 never launched. No DONE marker is expected. The frozen driver closed with the exact expected FileExistsError at the permanent Q3 guard after G3 scoring at14:28 Shanghai. Driver and engine gone, matching STOP preserved. Any other stop remains binding. No baseline/default change.

## Frozen setup and scoring

RTX5060Ti16GB,32GB system RAM; Basalt v0.9.0 binary hash d560556aa314c0da5722aeb1d72953ce2f48ab89f53a0a8146ae7921f204de9f. These are configured systems, not a controlled quantization or runtime-version experiment. Gemma26 NVFP4 pack47b5c5a4fcabee663544a4a6b1f7551bfe780b4925b02b6f1cd0ff5ae8e2db9d; Qwen4 NVFP4 pack82d6bdee6ec49ecf56ba38c55265d698d0954070ca8089c368820c14bfdd9371. Pack identity inherited from pre-generation freeze. Historical reports/configuration remain intact below and beside this report.

All175 problems added in LiveCodeBench v6:43easy/52medium/80hard. Same frozen prompts and Python-only extraction, matched repeat/ordinal seeds20261219+1000*repeat+ordinal. One request at a time, native templates,40960context,32768output cap,8192answer reserve, temperature1.0,top_p0.95,top_k20,min_p0. Effective thinking budgets24576Gemma/24560Qwen; reported reasoning can include wrap tokens. Speculation off, all875 draft counters zero. Fixed expert caches2700/7000; Gemma diagnostic tiers frozen, Qwen adaptations off. Gemma fp16KV, Qwen int8KV; allocations differ. No tools, repair, chooser or repository editing tested. No causal comparison against the earlier distinct llama.cpp faceoff.

All875 payloads checked against the frozen request builder; question-ID/seed joins, final-only extraction, gens, verdicts and ok-marker hashes verified. Five controls match exact expected per-problem results under pinned image65390d4781eb6bde2726afb0896dfb1bc7bf1bef70e15f4b44aaabdce79f87c7. Saved commands checked network none, read-only root, unprivileged user, dropped capabilities, no-new-privileges,8GBmemory/swap cap and4CPUs. No new model calls or completed scoring repeated. First350/525/700 checkpoints, interruption archives, frozen/amended sources and old488 plus STOP byte-identical.

## Descriptive uncertainty and overlap

Problem-cluster bootstrap95% interval for Gemma minus Qwen **13.43 to23.14 percentage points** (10000 resamples, seed1, sample175problems retaining both repeats). Within-problem model-swap permutation retains both repeats per cluster;10000draws,seed1,add-one p=0.00009999. Per-repeat exact two-sided McNemar p=5.6531e-8 and6.0385e-7. These calculations describe saved data; post-results shortening, prior exposure and configuration differences preclude a preregistered confirmatory claim.

Repeat1 overlap both/Gemma-only/Qwen-only/neither98/38/4/35;repeat2 104/34/4/33. At least one pass across two repeats:123/23/2/27; passes in both repeats:81/47/4/43. Combining models requires a perfect chooser assumption that was not tested. Repeats share problems and are not350independent problems per model.

## Runtime, memory and retained misses

Median completed-request wall token rates:Gemma77.97/78.53 versus Qwen83.89/84.30tokens/s; corresponding server decode78.1/78.7 versus85.5/85.7. Gemma request sums8.172/8.187hours;Qwen6.618/6.623hours. Gemma produced2222485/2236554completion tokens;Qwen2051516/2063488. Different lengths affect elapsed time; startup, scoring, discarded partial requests and deployment downtime excluded. These are varying benchmark requests, not a fixed-length throughput test or uptime result.

Minimum free system RAM at15s samples:Gemma6.93/15.09GiB, Qwen2.31/1.39GiB. Device-wide peak GPU13480/13453MiB vs15232/15206MiB. Owned RSS peaks8364044288/8365178880B vs11626242048/15757012992B. Host activity differs and samples miss peaks; use these as observed headroom, not intrinsic model allocation or guaranteed coding capacity. SupplementaryG3:78.65wall/78.9decode tokens/s,8.284request hours,minimum14.82GiBfreeRAM,peak13577MiBGPU. Raw telemetry withheld; aggregate memory is not independently reconstructible from public rows.

Gemma length finishes4/2/3; syntax failures4/1/1; all have extracted code. Qwen all stop; repeat2 empty frozen extractions at65/100/105 remain failed, not repaired or excluded. Empty code parses as empty Python, so zero syntax errors does not imply complete answers. Nonempty final/code and stop do not prove completeness. Two Q2 interruptions (low-RAM/HTTP500 ordinal97 and user reboot ordinal100) discarded unfinished work, preserved archives and resumed the same seeds under explicit authorization. Pause-to-next-request55m09s and11m50s include recovery/loading. Earlier startup/overlap stops and scoring/shutdown recovery history remain in the historical record; shutdown cause was not proved. Guards unchanged:engine2GiB,driver1GiB45s,shutdown90sfail-closed. G3 closure is planned, not automatic recovery authorization.

## Evidence and reproduction

Run `python -B analyze_closeout875.py` beside `closeout875.csv` and `closeout875-analysis.json` using Python3. It validates denominators,matched seeds,draft counters and reproduces scores,difficulty,overlap,token/time summaries and clustered arithmetic. `closeout875-audit.json` records private verification/memory aggregates; `closeout875-provenance.json` retains original source hashes and transformations. Public release excludes problem text/IDs, prompts,candidates,raw replies/logs/telemetry,weights and private drivers. It cannot independently regenerate or rescore answers. No third-party benchmark or weight redistribution. No claim of unseen-task performance or general repository coding quality. E39 outstanding follow-up remains unresolved.

Next in authorized order: separately publish and verify new Porsync article, then qualify restricted Gemma-only speculation, then Gemma pi+Patchsmith repository validation. Both future studies unrun here; no performance or default-switch claim.
