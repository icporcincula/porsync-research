# E59 results: model-driven versus harness-driven context management on Bonsai 2.5 (not testable)

2026-11-30. Outcome: **`not_testable`, with `api_not_used` confirmed.** No scored run was made. Only unscored calibration (669 attempts, all calibration pools, no scored task touched) was run, in nine runs documented as Amendments A1 to A6 of the [execution protocol draft](e59-execution-protocol-draft.md). Public accounting: reduced rows, analyzer and provenance in the public evidence package for E59.

## Question

At a context budget where Patchsmith v5's own compaction binds, does giving Ternary Bonsai 2.5 27B PTQ1 a model-driven context API (`collapse_events`, `retrieve_event`, a live usage line, an 85% pressure notice) keep verified-task success and cut input tokens versus the harness's elision of old tool output? The design reimplements the idea behind NVIDIA's model-driven context management post; it is not their code and no NVIDIA result is replicated.

## Pre-declared rule

Calibrate arms A (harness elision) and B (none) on unscored tasks. Choose the loosest budget where B passes below 0.70 and A exceeds B by at least 0.20. If none qualifies, stop as `not_testable`. Check that arm C (model-driven) makes collapse calls in at least 30% of attempts, else `api_not_used`. Scored runs (A and C, two repeats, task-cluster bootstrap, margin -0.10) needed explicit approval and were never started.

## What was run

All runs: pinned Bonsai weights and sampler, PrismML llama.cpp runtime, Patchsmith v5, 25 turns, one slot. The server context was 32,768 except where stated.

| Run | Pool | Budgets | A / B successes (of n) |
|---|---|---|---|
| Grid 1 (partial) | 14 calibration tasks | 6000, 8000, 12000 | 11, 13, 13 / 13, 13, 10 of 14, 14, 14 / 14, 14, 11 |
| Grid 2 | same | 2000, 2500, 3000 | 3, 5, 7 / 2, 5, 0 (B at 3000 stopped after 2) of 14 |
| Long pool | 12 longer tasks | 6000, 8000, 12000, 16000 | 4, 11, 12, 10 / 4, 11, 11, 12 |
| Chain, 5 filler | 12 pipeline tasks | 12000, 14000 | 5, 11 / 4, 12 (C at 12000: 2 of 12, 0 collapse calls) |
| Chain, 12 filler | same | 14000, 16000 | 3, 2 / 2, 3 |
| Chain, 2 filler, 12 stages | same | 9000 to 12000 | 0, 2, 3, 9, 9, 12 / 0, 2, 4, 7, 11, 11 |
| Chain, 12 filler, 64K server | same | 24000, 40000 | 10, 12 / 12, 11 |
| Chain, 12 filler, 64K server, padded system prompt | same | 32000, 40000, 48000 | 0, 2, 0 / 0, 5, 12 |

Arm C with the padded prompt (64K server): 40000 gave 2 of 12, 48000 gave 12 of 12, and **zero `collapse_events` or `retrieve_event` calls in all 24 attempts**.

## Findings

1. **Compaction rarely binds where it can help.** On the small and long pools the largest prompt was about 3.2K tokens, so the 60% elision point never fired; A and B differ only by sampling noise. When budgets were squeezed to make it fire, the failure that appeared was reply truncation: the completion cap is the budget minus the prompt, and thinking plus tool-call JSON overran it (`truncation`, and HTTP 500 tool-call parse failures). Neither arm addresses that. Above the headroom cliff both arms succeed.
2. **A larger server context did not help.** At 64K and budgets 24,000 and 40,000 on the chain pool, both arms succeed (A 10 and 12, B 12 and 11 of 12), so there is nothing for compaction to fix.
3. **A padded system prompt makes compaction bind, and the harness elision then hurts.** Appending an inert 64,000-character handbook (about 16K tokens) put prompts near 22.6K tokens at turn 1. At budget 32,000 the headroom was about 3K and every attempt truncated (24 of 24). At 40,000 A had 2 of 12 (ten loop stops) against B's 5 of 12; at 48,000 A had **0 of 12 (all loop stops) against B's 12 of 12**. Mechanism: once the harness stubs old tool output the model re-reads files and Patchsmith's loop detector ends the attempt. This is an interaction between Patchsmith's elision and its loop detector, not evidence about model-driven context.
4. **The model did not use the API.** Arm C made no collapse or retrieve call in any of its 36 attempts (12 at chain budget 12,000, 24 with the padded prompt), including the squeezed 40,000 cell where 10 of 12 attempts ended in truncation or server error. The tools and the 85% notice are wired in (code path and unit tests verified; transcripts do not record the tool list). The notice never fired at 48,000 because usage stayed under 85%; at 40,000 the failures were headroom truncations, which a compaction call does not cure. C's 12 of 12 at 48,000 reflects only the absence of the harness elision.

No cell on a full pool (12 or more tasks) satisfies the selection rule (B below 0.70 with A minus B at least 0.20). One 4-task pilot cell does nominally: the chain-pool pilot at budget 12,000 (A 2 of 4, B 1 of 4, difference 0.25), a one-task gap. Its 12-task replication at the same budget gave A 5 and B 4 of 12 (difference 0.08), so the pilot cell is treated as noise and not selected; the analyzer reports it under `cells_meeting_rule_at_any_n`. The nearest full-pool earlier cell (small modules, 11000) has A 9 and B 7 of 12, a gap of 0.17 within noise, and the padded 40,000 cell has the wrong sign.

## Decision

E59 stays `not_testable` on Bonsai 2.5 at 32K and 64K with these pools; `api_not_used` is confirmed for arm C. Scored arms A and C were not run, so the claim "model-driven context keeps accuracy and cuts tokens" is neither supported nor refuted. A headroom-aware pressure notice, a pool that fills 40K or more of context without padding, or a model that actually uses a context API would each be a new pre-declared study (E60), not a tuning of this one.

## Limits

One model, quantization, runtime, reasoning policy and harness; synthetic hand-authored tasks; budgets were varied after seeing results (the extensions are disclosed as amendments, calibration data only); token counts use Patchsmith's approximation of server counts; the padded prompt is an artificial fixed prefix; 12 to 14 attempts per cell (one repeat), so single cells are noisy. The collapse and retrieve counts come from the recorded tool calls in each request log. Calibration rows are labels recorded by the runner; hidden suites, tasks and transcripts are withheld. No paid API was used. E39 follow-ups are unchanged.

## Follow-ups

- Verify the tool list actually sent to arm C in a request log, or record it going forward.
- Consider clearing the loop-detector interaction (stubbed outputs followed by re-reads) as a Patchsmith defect separate from this study; do not tune it on E59 tasks.
- An E60 study would need its own pre-registration before any scored run.
