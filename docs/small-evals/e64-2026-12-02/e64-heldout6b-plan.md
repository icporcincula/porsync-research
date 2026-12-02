# E64 held-out confirmation, sequences 7 to 12 (plan frozen 2026-12-02 before collection; redacted release)

Status: **frozen before collection**. Follows [the first six-sequence run](e64-heldout6-results-2026-12-02.md) (`promising_underpowered`, D = 7 of 12). Same stack, settings, arms, note writer, consolidator, failure handling, resource rules and outcome definitions as [the first plan](e64-heldout6-plan.md); none were changed after seeing the first run's results.

- Pool: six new hand-authored sequences x five tasks; self-check 30/30 before model collection. Fixtures and hidden tests withheld.
- Runner and output stores withheld; 90 attempts. Planted wrong notes and harm fact regexes were committed before collection.

## Variance from the first run (for sizing)

Per-sequence difference in follow-on passes, consolidated minus online: +1, +1, 0, +2, +2, +1 (mean 1.17, sd 0.75). For the 12-sequence pool the standard error of the mean is about 0.22 (an informal t of about 5 if the variance held). Detecting a true mean difference of 0.5 per sequence with 80% power needs about 18 sequences at this sd; with 12, a true difference near 0.65 or larger. The first six were chosen by the same author as the second six, so the sd is optimistic. This is a planning number, not an inference.

## Decision rules (frozen)

1. **Replication, new six alone:** the same rule as before. D = consolidated minus online follow-on passes (of 12). `promising_underpowered` if D >= 3, harmful passes <= 1 and consolidated is below online in at most one sequence; `no_detectable_benefit` if -1 <= D <= 2 (or D >= 3 with 2 or more harmful passes); `consolidation_hurts` if D <= -2; otherwise `inconclusive`.
2. **Pooled, all twelve:** D (of 24). `supported_on_12` only if D >= 6, pooled harmful passes <= 2, consolidated is below online in at most two sequences, and rule 1 for the new six is not `no_detectable_benefit`/`consolidation_hurts`. If the new six alone fail rule 1, the pooled result is reported but the headline is that the first result did not replicate.
3. Per-sequence paired differences and the exact counts are reported; no p-value claim. The label is "auto-accepted (test-verified)" and nothing licenses a router, default or product change.

## Limits (as before, plus)

The two halves share an author and a design, so replication is within-design, not independent. The pooled analysis includes the first six, which informed this plan.

## Freeze provenance

Plan and runner support frozen at private source commit `6e03d63e530ff2852c09274e7f71e540c3bc3ffc` before this round. Round 1 pool was separately frozen at `46e8e40e`. Original-source byte hash and redactions are in provenance.json. These private revision identifiers are provenance, not public code links. Later-round thresholds were set after earlier outcomes; round 3 is a revised-design replication, not a clean confirmation.
