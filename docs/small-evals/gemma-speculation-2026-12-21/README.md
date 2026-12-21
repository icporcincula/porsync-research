# Gemma 4 26B speculative decoding results, 21 December 2026

Drafting cut the time to produce 48 answers by 43.7 minutes on the RTX 5060 Ti. All 48 matched requests finished sooner with drafting. The extracted code matched byte for byte in every pair, including the seven pairs where both answers failed.

| Basalt v0.9.0 | Repeat 1 | Repeat 2 | Total | Request time | Operational time | Passes per operational hour |
|---|---:|---:|---:|---:|---:|---:|
| Off (spec 0) | 20/24 | 21/24 | 41/48 | 7,282.6 s | 8,122.2 s | 18.17 |
| On (spec 7) | 20/24 | 21/24 | 41/48 | 4,673.0 s | 5,501.3 s | 26.83 |

Operational time includes fresh server startup and shutdown per answer. Judging ran separately. The drafter had 365,286 of 506,448 proposals accepted (72.1%). The [inference snapshot](inference-blocked.json) retains medians, p90s and sampled memory.

## What the sample supports

Four problems per difficulty and platform/interface group, two matched seeds each. With equal group weights, both passed 85.42% and the throughput ratio was 1.476 (95% interval 1.449 to 1.506). Weighting the six groups by their counts in the 175-problem set gives an estimated 78.14% for both, 13.80 versus 20.29 passes/hour and a ratio of 1.470 (1.440 to 1.510).

The frozen analysis resampled problems within groups 10,000 times with seed 20261222. Both estimates met the planned thresholds of a lower ratio bound above 1 and a lower pass difference bound of at least -10 percentage points. Delivery was 48/48 each. With zero discordances the pass and delivery differences and their bootstrap bounds are all zero. Resampling cannot introduce unseen disagreements. These 24 previously exposed problems cannot establish equivalence on new problems or predict repository work. No default changes. Pi and Patchsmith testing is deferred.

## Scoring recovery and reproduction

After authorization, the earlier scoring STOP was archived. The revised guard checks the driver's creation time and blocks ambiguous identities. All 108 frozen hashes, 1,056 saved artifacts and four candidate inputs were rechecked. The repeated isolated control matched all three expected verdicts and exited successfully. The pinned E20 judge ran each candidate once with a six-second test timeout in network-disabled Docker. Results matched by ID and evaluator index. No regeneration or candidate retry occurred. The mounted evaluator source tree lacked a separate premeasurement pin.

Run `python -B check_scored.py` here to compare [reduced results and original scoring hashes](scored.json) against the earlier rows and recompute [the frozen analysis](analyze.py). We added one Boolean verdict per attempt using the existing anonymous cluster numbers. Raw problems, code, IDs, judge logs and local scripts stay private. The public check reproduces arithmetic only. Code equality and hidden-test verdicts require the private files.

## Historical snapshot before scoring recovery

### Historical - 21 December 2026: all 96 inferred; scoring blocked by a new STOP

All 96 scheduled Gemma-only attempts completed at 21:01:43 Shanghai. Every final answer delivered extractable code; no inference failures, retries or additional diagnostic requests. All 96 request/seed/final-only extraction and artifact joins, quiet descendant/port receipts, and 108 frozen source/model/control/guard hashes were checked after inference. The original driver exited; measurement stderr is empty. Three synthetic qualification smokes remain excluded.

Before any candidate judging, a new post-inference wrapper ran the pinned E20 control in the required isolated image. Its output exactly matches the pinned per-problem vector (true, false, false). During control teardown, the wrapper incorrectly checked only whether the old driver PID existed. Docker/WSL had reused that PID with a different creation time. The resulting assertion created a NEW STOP. The control has an output but no accepted success receipt; zero candidate batches started. This is a scoring harness defect, not a model failure. The executed wrapper and terminal records are preserved. The new STOP remains binding and is not archived or removed. No automatic recovery or scoring relaunch. The same one-shot continuation is disabled.

[Reduced 96-row inference accounting](inference-blocked.json), [offline checker](check_inference_blocked.py), and [source hashes and transformations](inference-blocked-provenance.json) distinguish completed inference from unstarted candidate scoring. Per-arm timing totals, median/nearest-rank p90, actual draft counters and sampled-memory limits are descriptive unverified-completion evidence only. Candidate pass rates, paired correctness discordances, equal/population-weighted bootstrap results and verified/hour remain unavailable. No winner or accuracy-preservation claim. Frozen inference scripts, source/model/configuration, analysis and all original outputs remain unchanged.

Remaining work is candidate judging and frozen analysis under later direction consistent with the binding STOP; this release does not authorize recovery. Twenty-four exposed historical clusters cannot establish unseen generalization, tight noninferiority, repository-coding ability or human acceptance. Permanent comparison/old488 STOPs and Q3 guard remain unchanged; historical qualification STOP evidence and the live comparison article are preserved. GG/pi/Patchsmith stays pending; defaults unchanged; E39 follow-up unresolved.

## Historical qualification and launch snapshot

## Current ? 21 December 2026: matched qualification passed; 96-attempt study running

The owner explicitly authorized one archive of the unchanged original engine-conflict STOP after offline review, fixes and tests. All later STOPs bind. Owned descendant cleanup now retains PID/creation-time identities after parent exit and confirms engine absence and dedicated port release twice. Sixteen final offline checks passed, including real descendant cleanup, active HTTP STOP, metadata-error terminal records, PID reuse, port conflicts, model/KV mismatch, paired schedule and analysis arithmetic. Premeasurement fixture/indentation/transcript handling failures were corrected and retained privately; none produced a scored request or retry.

A new matched excluded smoke pair qualified effective cache2700, fp16 KV identity, context40960, thinking24576, output32768 and answer reserve8192. Off actual drafts0/0/0; on667 proposed,581 accepted,86 rejected (proposed minus accepted). Both completed quiet shutdown. These synthetic counting requests are compatibility evidence, not a speed or accuracy result. Three total synthetic smokes, including the original off, stay outside the96.

Protocol, serialized runner, schedule, source/model/control hashes and analysis were frozen before measurement. The restricted96 Gemma-only attempts have started on a dedicated endpoint with fresh server per attempt. No judging yet. [Reduced snapshot](resume-status.json), [offline checker](check_resume.py), [frozen protocol](protocol.md), [analysis](analyze.py), and [provenance/transformations](resume-provenance.json). Final off/on evidence awaits all96 plus isolated pinned-image/control scoring, verification and release. Raw benchmark artifacts and private runner remain withheld. Permanent comparison/old488 STOPs and Q3 guard unchanged. Defaults unchanged; pi/Patchsmith remains pending until speculation closeout. E39 follow-up remains unresolved.

## Historical qualification stop (superseded only by the explicit authorization above)

## 21 December 2026: unexpected STOP during qualification

The hidden single-use serialized scratch runner passed four synthetic safety tests. One excluded off smoke completed on the fresh endpoint: actual proposed/accepted/rejected draft tokens 0/0/0, fixed 2700 expert cache, context 40960, thinking 24576, output cap 32768, answer reserve 8192. It used the prepared sampling profile and a synthetic counting prompt, not a benchmark problem. Startup 12.766 s, request 9.859 s; 697 completion tokens. The smoke checks final delivery, not answer correctness or benchmark performance.

Before starting on, the runner detected an active Basalt process and created an unexpected STOP. It awaited its server parent's exit but lacked a complete owned-descendant/quiet-GPU shutdown gate. The conflicting engine identity was not captured; attributing this to its own teardown race is plausible, not proven. No on launch/request, no 96-study measurements, no judging, no fit or speed comparison. Subsequent enumeration found no engine. No OOM or unsupported-fit finding is established. The new STOP remains binding; no automatic recovery or continuation launch is permitted. All three permanent comparison/old-run guard hashes were verified unchanged.

[Reduced status](qualification-stop.json) includes actual off counters, timings and two memory samples at a nominal 15-second interval (sampled peaks are lower bounds). The reported operational time is provisional because complete quiet shutdown was not established. These data do not qualify on or the matched pair. [Offline consistency checker](check_qualification.py) validates reduced accounting, not runtime activation or causal attribution. [Source hashes and transformations](qualification-provenance.json) preserve provenance; raw prompts, outputs, logs, private runner and third-party artifacts remain private.

Next: review/test descendant identity and quiet shutdown, source/model/KV and safety gates without launching; obtain later owner direction under the unexpected STOP before further live qualification. Freeze only after qualification succeeds and before all 96 measurements. Then infer once and judge in the pinned isolated image with exact control. GG-only pi brief plus Patchsmith v5 (20 tasks x2, speculation off) remains unrun behind adapter/revision and parent/reference fixture qualification. Wider 2x2 unrun; defaults unchanged; E39 follow-up unresolved. The comparison article and its pinned evidence remain complete, as documented below.

# Gemma-only speculative decoding: preparation, not results

21 December 2026. Authorized order follows the now-published Basalt09 comparison and its live-verified Porsync article. Restricted original outcome-independent selection:24 problems x2seeds xoff/on=96. Six equally sampled difficulty/platform-interface strata; original benchmark population weighting must also be reported. Reused benchmark, not unseen validation. No Qwen, extra replays or completed retries. Original larger proposal remains historical and has not run.

Both installed GPU-plan queries returned successfully with fixed2700cache,fp16KV,40960context and spec0/7,suffix0. [Reduced planner estimates](preparation.json) preserve requested settings and numeric allocation estimates. They do not establish runtime fit or assistant draft activation. No server/inference/judge was run for this new study. Runner, safety tests, bounded activation smoke and measurement freeze remain pending. No performance claim. No actual defaults changed. Baseline remains unavailable and is not silently replaced.

Before measurement: verify owned fresh server per attempt, identical effective cache/budgets, off draft0,on proposed/accepted/rejected counters; serialize under independent STOP and memory guards. Preserve startup cost in operational latency. If unsupported document blocker, never force fit by changing one arm. Judge later in pinned network-isolated container with exact control. Planned clustered analysis retains two repeats per problem; accuracy, delivery and verified/hour with uncertainty, all failures retained. No measurements exist yet.

Next ordered study is GG-only pi brief then Patchsmith v5 implementation,20 existing repository tasks x2repeats,speculationoff. Adapter revision and parent/reference fixture qualification unresolved; disposable isolated copies only. No historical head-to-head or human-acceptance claim. Wider2x2not authorized. E39 outstanding follow-up remains unresolved.

The [new article](https://www.porsync.com/research/gemma-26b-qwen4-35b-basalt09-livecodebench-16gb) was independently verified live14:51Shanghai, including research/model indexes, earlier article and six evidence links pinned to publice342314ebe20fc8142f12e9adf684d3818b30918. Site source33cc274063b064ccb5bde16d767da3bb1de5e5a4. Research/entity checks,TypeScript,changed-file lint,production build passed; full-site lint has existing failures in unchanged files.

Only selected reduced planner/configuration/status metadata are released. Problem IDs,text,schedule order keys,raw logs,weights,private implementation remain withheld. Planner report is not inference reproduction. [Provenance](provenance.json) records private-source hashes, not a redistribution license. No third-party artifacts distributed.

Offline follow-up after STOP: an unlaunched shutdown candidate now records descendant identities and termination receipts, waits for descendants, and requires two engine-absence/port-release observations. Seven synthetic tests pass, including lingering descendants and recycled PIDs. This does not qualify live shutdown or resolve on activation. Full error-path review and active-request STOP coverage remain pending; no inference resumed. [Candidate provenance](runner-candidate.json).
