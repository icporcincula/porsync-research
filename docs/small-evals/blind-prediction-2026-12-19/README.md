# Blind prediction frozen study: failed execution

2026-12-19 publication. All 36 scheduled slots were recorded (12 tasks, three arms, one draw). All 36 first requests failed HTTP 500; each slot ended with execution_error, no retry. No cause is established. This supplies no evidence about model or gate quality. Diagnosis is separate; no replay was performed for publication.

Frozen private protocol revision: 94124b3d93b30424edd763abd212386e1c2b7d66. Stock, generated and verified arms used shared task/brief bytes, 30 turns, 30,000 context tokens, one outer attempt and 900-second execution budget. Request timeout 120 seconds; checks 20 seconds bounded by remaining time. Declared model Qwen4-35B-A3B NVFP4 on Basalt v0.7.0; alias discovery does not attest backend identity. Generated gate allowed two attempts; verified added blind prediction. Deterministic rotated S/G/V order, not random allocation. One transport retry permitted only for proven connection refusal, not HTTP errors.

For each arm candidate pass C, returned pass R and returned repair T are 0/12 scheduled. Independent stored candidate and returned grades are failures, not missing grades. No done slots: both false-completion counts are zero; conditional rates among done are undefined (0/0). All 36 returned/candidate bytes equal. These are failed-execution accounting outcomes, not quality estimates.

Each paired contrast (verified minus generated primary; verified minus stock and generated minus stock secondary), for T and exploratory C/R, has both/A-only/B-only/neither = 0/0/0/12, difference 0, exact McNemar p=1. All 12 pairs have recorded grades, so complete-pair sensitivity matches scheduled accounting. These degenerate tables support no superiority or equivalence inference.

Usage is null for all 36 requests (coverage 0/36), never zero tokens; monetary cost unpriced. No generated expectation or prediction was obtained. Agreement, owner validity, both-wrong, wrongful-block attribution and final accepted validity are unavailable, not zero-quality rates. Pi preparation time and usage are outside scored execution and not available in this reduced release. Request timing and completion mode are not established by these reduced rows; slot time is separate from product execution time. No fabricated token, energy or rate estimates.

Known advisory brief errors were preserved, not repaired; synthetic tasks, incomplete coverage, authored literals, possible family exposure, one sample and same-model prediction limit interpretation even had execution succeeded. No quality result or causal attribution follows from this run. E39 outstanding follow-ups remain unresolved.

Only reduced schedule ordinals, scalar outcomes, source hashes and offline arithmetic are released. Raw requests, task/brief text, code, hidden/reference material, traces, logs, private paths and runner remain private. Hashes establish provenance, not access or independent regrading. Run `python analyze.py` offline to reproduce summary.json. The analyzer does not call any service.


## Diagnostic addendum ? 2026-12-19

Subsequent offline diagnosis found 36 engine RAM-guard request stops during 00:20:09?00:22:44 (UTC+08:00), matching the frozen run window and 36 first-request HTTP 500 failures. The engine snapshot contains 36 cancelled records with zero generation in that window. This supports RAM-guard cancellation as the infrastructure cause by time/count correspondence; server logs lack client request IDs, so a formal per-request join is unavailable. Which processes consumed the RAM remains unresolved. Original outcomes and missing usage remain unchanged; engine zero generation does not replace missing client usage. No model-quality claim follows.

A separate synthetic probe returned HTTP 500 in 0.36 seconds with 1776 MiB free below the 2048 MiB guard (host free RAM before probe: 1763 MiB). It matched tools and generation settings but deliberately used different messages and token count; no tools executed. Docker was idle with no active containers: this covers initial-request conditions, not concurrent worker load. It is diagnostic evidence, excluded from scored evidence. A later tiny request (24 prompt tokens, eight generated) establishes only that request's completion. Original HTTP error bodies were discarded by transport and cannot be recovered from the scored ledgers.

[Reduced diagnostic data](diagnostic.json) retain aggregates and withheld-source hashes only. Raw logs, requests, private paths and personal information remain withheld. Sustainable RAM headroom under representative synthetic worker load remains unverified; proposed readiness margins are not validated thresholds. No scored replay, live call, product change or new study freeze was performed for this addendum. E39 follow-ups remain unresolved.


[Separate prospective follow-up results and limitations](FOLLOWUP.md). Original HTTP 500 records above remain unchanged.
