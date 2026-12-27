# Does one adjacent edge case catch what a single reproducer misses? 27 December 2026

Exploratory. CPU only, no model run, no default changes. Written after part 1 and before any fresh issue, fix or test was seen.

## 1. The nine diagnosis cases (retrospective, done first)
Nine adjacent checks were written from the issue and existing reproducer, hashed (`nine/SHA256SUMS`), then run. `blind_score.py` read only
the 27 `candidate.diff` files the ledgers name, checked each SHA-256, and returned ids, hashes and outcomes. No agent saw patch text,
errors or logs. These nine were picked because every mode failed on them, so their catch rate says nothing about ordinary cases.
They are never scored again as fresh.

## 2. Fresh cases
`select_fresh.py` states the rule. The author sees issue title and body only. For each case the author either writes one reproducer and one
adjacent case, or excludes it from the issue text alone (feature request, or no testable expected behaviour), giving the reason.
Upstream source on either side of the fix is not opened. All files are hashed before the first run and never edited afterwards. Failures are
reported, not repaired.
- Reproducer valid: a test failure on the buggy code, a pass on the fixed code, each twice. A collection error does not count.
- Adjacent valid: passes on the fixed code twice. Whether it also fails on the buggy code is reported and not required.

## 3. Stand-in wrong patches (offline check validation, not model scoring)
`variants.py` makes imperfect versions of each upstream fix mechanically: drop one changed block, keep one changed block, or one small AST
change on a changed line. At most 20 per case, chosen by hash. The gate accepts a variant if visible tests and the reproducer pass.
Withheld upstream tests grade it. Report, over accepted variants: how many wrong ones the adjacent check also catches, and how many
that pass the withheld tests it rejects. Cases weigh equally in the mean; 95% percentile bootstrap over repositories, 10,000 draws, seed 1227.
Such variants are near the upstream fix, unlike model patches. No claim about Qwen4 follows from them.

## 4. Later model scoring
See `NEXT-PROTOCOL.md`. Nothing in parts 1 to 3 replaces it.
