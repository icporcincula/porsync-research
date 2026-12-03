# E39 router follow-up, stages 1-4 and closure (2026-12-02 to 2026-12-03)

Closed by user decision on 2026-12-03, not because the open questions were answered. The router default stays frontier-only. One machine (16 GB GPU), one local model (Edge0-120B-q3k), a Sonnet subscription CLI as the frontier lane, no paid API. Each stage ran once from a frozen plan.

## Results

| Stage | What ran | Frozen-rule outcome | Reading limits |
|---|---|---|---|
| 1 revision 2: RAM-health calibration | 27 requests (3 rounds of 6 short plus 4k, 16k and 28k-word prefills) | `incomplete_or_latency_exceeded`; 27/27 HTTP 200 and correct, no fault | Available RAM fell to 0.0 GiB during healthy requests, so a free-RAM floor does not separate healthy from unhealthy states here; no safe floor derived. Four requests exceeded 2.0x the round 0 median and latency rose over the session. No pressure was applied. Revision 1 was aborted (client defect, hard-floor conflict) and is not scored. |
| 2: natural faults and recovery | 72 requests, 8 rounds, same mix, no added pressure, no injected fault | `natural_recovery_unobserved`; 72/72 correct, no fault | The draft's floor-based soak could not run without a stage 1 floor, so it ran at the natural operating point. Two requests exceeded 3.0x the round 0 median (both correct). Latency varied widely (long28000 41.6 to 127.1 s) and round 0 baselines were far below stage 1; no cause is claimed. The router was not in the path. Recovery from a natural fault was not observed. |
| 3: paired held-out routing | 24 fresh synthetic tasks, direct versus route, one run per arm | `route_supported`; both arms 24/24 final; local-only passes 17/24; 4 frontier repairs | Both arms are at the ceiling, so the paired interval [0, 0] is degenerate and is not evidence of zero risk. Route wall time median 358 s (57.7 s without the router clean-window wait) against 18.6 s direct. Two subscription usage-limit stops occurred at one task and a user-authorized continuation re-ran that task; arm order and quota timing differ across the run. No quota or saving percentage is claimed. |
| 4: canary after changes | 8 authored tasks, route | `difference_observed` (descriptive only); 8/8 final; local-only 6 versus 3 in the earlier closeout pilot | Three tasks newly passed locally. Eight tasks, one repeat; descriptive, not a tested improvement. |

## Not established

- Natural fault recovery (no natural OOM or prefill stall occurred).
- A calibrated RAM or latency health gate. The router's 2 GiB default RAM floor is never met while Edge0 is loaded; routing in these runs used a floor of 0.
- Live host/shadow evidence and health-history persistence (not pursued).
- Subscription quota impact, and any router default or promotion change.

## Released

Frozen plans and saved results for stages 1 and 2, and aggregate summaries for stages 3 and 4. Original-file hashes are in `MANIFEST.json`. Stage 3 and 4 plans, task fixtures, per-attempt rows, prompts, patches and transcripts are withheld, so stages 3 and 4 cannot be re-scored from this repository. Stage 1 and 2 rows are timing and correctness observations for synthetic arithmetic and marker-retrieval prompts. No model run was performed for this publication.
