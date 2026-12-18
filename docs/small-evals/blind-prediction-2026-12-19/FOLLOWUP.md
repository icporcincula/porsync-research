# Independent follow-up results — 19 December 2026

Stage 2 offline audit; no new model calls. Original HTTP 500 study remains unchanged. The first follow-up failed admission at 4088.17578125 MiB with zero started slots and zero scored calls; its 36 unstarted slots are not launch 2 outcomes. Fresh prospective launch 2 completed all 36 slots, 12 per arm. Infrastructure addendum c2841dc8 and prospective authorization f54c0ad9 precede launch 2. Same frozen tasks, composite briefs, cyclic order, product a57cfc8, model and budgets. No rescue or quality rerun.

| Arm | Candidate C | Returned R | Returned repair T | done / blocked / error |
|---|---:|---:|---:|---|
| Stock |12/12|12/12|12/12|12 / 0 / 0|
| Generated |12/12|9/12|9/12|9 / 3 / 0|
| Verified |3/12|3/12|3/12|3 / 0 / 9|

False completions: zero candidate and returned among 12, 9 and 3 done slots respectively. Candidate correctness is not returned correctness. Three generated invalid accepted expectations blocked independently correct candidates: wrongful blocks, with rollback and gate evidence. No such attribution is made for verified errors whose saved candidates fail.

Primary verified-minus-generated T: −0.50, both 3 / verified-only 0 / generated-only 6 / neither 3; exact two-sided McNemar p=.03125. Verified-minus-stock −.75 (3/0/9/0), p=.00390625; generated-minus-stock −.25 (9/0/3/0), p=.25. All 12 pairs complete; scheduled and complete-pair analyses coincide. C and R exploratory tables and paired cost medians are in followup-summary.json. No multiplicity correction or superiority inference.

Independent immutable-image restricted offline Docker reference replay adjudicated every parseable generation and prediction, including rejected attempts. Generated: 13 generation attempts, 10 correct and 3 wrong. Verified: 21 generations, 16 correct and 5 wrong; 21 predictions, 6 correct, 4 wrong and 11 malformed unknown. Prediction agreement 4/10 parseable pairs; 11 unparseable predictions excluded from that denominator but retained. One agreement was both wrong. Agreement is not truth. Six disagreeing predictions, with task counts in the summary. All actual message response roles were retained separately from request roles. Eleven prediction failures contain prose/fenced payloads rather than a single JSON object; this is response-format failure, not evidence of wrong expected output. No malformed generation was observed.

One generated regeneration (baseline-green); nine verified regenerations (invalid-case). Eight verified slots exhausted two invalid attempts; another verified error followed an agreed but wrong baseline-green case. Final generation gate acceptance: generated 9 correct / 3 wrong; verified 3 correct / 1 wrong (the latter verified but baseline-green, so no implementation prompt). Frozen-prompt acceptance alone misses that fourth case; this distinction is explicit. Parse/reject/accept attribution is inferred from request order and events and retains the frozen audit's limitations.

All 151 scored requests have usage records (38 stock, 62 generated, 51 verified); zero retries. Token counts, request seconds, total slot seconds, completion reasons, byte equality, corrections and paired cost differences are released with coverage. Monetary cost is unpriced, not zero. Pi preparation remains separate; its token usage is unavailable. Slot time includes owner grading outside the product deadline. Execution-only elapsed time is not independently instrumented; request time is not execution time. No energy estimates.

Reproduce: python analyze_followup.py. Compare JSON with followup-summary.json. Reduced ordinal rows and role-aware audit retain malformed/unknown cases without raw payloads. Source hashes disclose provenance only. Private protocol, task text, briefs, references, hidden tests, code, diffs, model responses, transcripts, raw logs and runner are withheld. Public analysis reproduces accounting, not reference replay or rescoring. Owner reference correctness is assumed. No new candidate execution occurred in this audit.

Small synthetic authored sample, harmful pi advice, incomplete test coverage, deterministic order, same-model verification, possible family exposure and single samples limit generalization. Declared service identity is not independently attested. RAM admission and per-request checks do not establish continuous memory coverage. No real-repository, causal, equivalence or product quality claim. E39 follow-ups remain unresolved. No product change, product release, website publication or delegation.
