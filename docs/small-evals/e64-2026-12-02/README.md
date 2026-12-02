# Offline memory consolidation: three rounds, no replicated benefit

Closed December 2, 2026 as a **mixed local result with no replicated benefit** over plain online notes for one model and task family. The first batch looked positive; the next two did not reproduce it. This is neither a success claim nor a failure of the idea or a finding about models generally. Outcomes are **auto-accepted (test-verified)**.

## Question and arms

Does an offline pass over a local coding model's own notes improve later coding tasks? All three roles—executor, note writer and consolidator—use Qwen3.6-35B-A3B Q4_K_M on llama.cpp v1.1.0. No weights change. Arms: none (no notes), online (notes carried forward), online_consolidated (same plus offline revision/retirement). Five tasks per sequence introduce, use and supersede a convention, then probe it twice. A wrong note is planted before task 4 for online arms. The primary contrast is consolidated versus online on tasks 4 and 5: 12 attempts per arm in each six-sequence batch.

## Evidence and chronology

| Round | None | Online | Consolidated | Difference | Frozen-rule decision |
| --- | --- | --- | --- | --- | --- |
| 1 | 1/12 | 2/12 | 9/12 | +7 | promising_underpowered |
| 2 | 0/12 | 9/12 | 7/12 | -2 | consolidation_hurts |
| 3, revised gate | 0/12 | 11/12 | 10/12 | -1 | no_detectable_benefit |

Each round completed 90 attempts without errors or aborts; “all completed” does not mean all coding tasks passed. Across the three variants, differences sum to +4 of 36 follow-on attempts per arm. This arithmetic is descriptive, not a pooled confirmation. Rounds 1 and 2 pooled +5 of 24 did not meet supported_on_12.

The audit covered all 151 applied edits by category, read the target and quote for 56 non-change edits, and read round 1 final stores. It did not individually verify the other 95 edits. Twelve edits corrected/retired planted notes, 83 natural-note edits cited convention changes, and 56 natural-note edits did not. Five README-citing retirements in one post-task-5 pass removed all five notes, including the current convention, without affecting a scored task. The gate checked evidence existence, not relevance. The harm proxy flagged one round 2 pass and was blind in another sequence.

Round 3 froze a stricter lexical relevance gate before collection: 82 edits proposed, 40 applied (31 natural-note edits and 9 planted-note corrections), 42 blocked, 0 harmful passes by the proxy. Online scored 11/12, leaving little room for improvement. A large benefit is ruled out at this size; a small one is not. This is the bounded study interpretation, not a formal equivalence bound or a general model claim.

## Files

- Round 1: [plan](e64-heldout6-plan.md), [results](e64-heldout6-results-2026-12-02.md); frozen at bf1cb074 (pool at 46e8e40e).
- Round 2: [plan](e64-heldout6b-plan.md), [results](e64-heldout6b-results-2026-12-02.md); frozen at 6e03d63e.
- Round 3: [plan](e64-heldout6c-plan.md), [results](e64-heldout6c-results-2026-12-02.md); frozen at 2d3e11e2.
- [Edit audit](e64-edit-audit-2026-12-02.md), [development-only pilot synopsis](e64-dev-pilot-2026-12-01.md), [runner/rules description](runner-method.md), [analysis](analysis-summary.json), [offline table analyzer](analyze.py), [redaction provenance](provenance.json).

## What this does not show

One attempt per cell; one author wrote all tasks and tuned development prompts; one model plays all roles; single-shot tasks with a ceiling; the harm regex is a lower bound; three design variants of one task family. Later thresholds and the round 3 gate were set after seeing earlier outcomes. Round 3 is a revised-design replication, not a clean confirmation. No router, default or product change is licensed. E39 follow-ups remain open.

A harder family with room above the online baseline, several attempts per cell and a second task author would make another test informative. Development pilots were tuning only, with discarded task-defect/generic-note runs, ceiling effects and no reliable arm separation at n=8.

## Reproduction and availability limit

Fixtures are withheld so they can be reused, so the numbers cannot be re-run from the public repo. Hidden tests, dev sequences, planted-note text, raw stores/transcripts and per-attempt model outputs are excluded. Runner code is omitted because it embeds fixture text; runner-method.md describes it instead. Released pass/fail tables support arithmetic checking only, not independent rescoring. Every transformed source has its original SHA-256 and transformations in provenance.json. Historical “private/unpublished” statements are superseded only for these selected artifacts. No private history, credentials, personal information, private paths, weights or binaries are published. No model runs, GPU actions or paid API calls were performed for publication.

Credit to the llama.cpp authors, the Qwen team and ggml-org (GGUF provider).
