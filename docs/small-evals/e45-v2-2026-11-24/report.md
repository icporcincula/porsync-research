# E45 v2 cohort report: local lane field trial, 60 eligible tasks

Date: 2026-11-24. Protocol e45-v2, verdict rule `auto-verdict-v1`, seed 45, 1-in-5 read-only spot audit. Cohort sealed with `e45v2_report.py power --seal-out tmp/e45v2/cohort-seal.json` (cohort sha256 `068b9a2ad0ae56fb4d92f3d214c7faeceaad7dacec2453df0d92b3c40299c274`; seal file sha256 `157B16A24AA6074F134F35A3EF5D063A1B12792D96FF40B4FB372D037266F012`). Log valid, 60 eligible, 0 ineligible, 0 deviations, 121 lines. The e45-v1 log is unchanged.

Setup: Inkling 2 Mini IQ3_XXS + Patchsmith v5b + llama.cpp on one shared 16 GB GPU, one-way escalation to a `claude -p` Sonnet arm (subscription only, no API spend). Outcome label throughout: **auto-accepted (test-verified)**. This is not user acceptance. Tests are operator-written, so a high rate can mean weak tests; the spot audit is the check, and the operator read all 11 audited diffs and reported them good (the diffs and the audit file are withheld; the author of this report did not judge them).

## Result in one paragraph

Local first pass: 26 of 31 (84%). Frontier arm: 29 of 29. Single-file and multi-file tasks passed locally 10 of 10 each. New-script and scorer-summary tasks did not: 6 of 11 locally. All 5 local rejections are escalations; the frontier recovered 4 of them and did not run on the fifth (usage limit). No category meets the promotion conditions, and the router is unchanged.

## Primary table: frozen first-pass verdict (escalation counts as rejected)

| Merged category | Tasks | Local arm first-pass | Frontier arm first-pass | Held-out local n |
|---|---|---|---|---|
| single-file | 19 | 10/10 (100%) | 9/9 | 3 |
| multi-file | 19 | 10/10 (100%) | 9/9 | 4 |
| new-script/scorer | 22 | 6/11 (55%) | 11/11 | 4 |
| all | 60 | 26/31 (84%) | 29/29 | 11 |

Within new-script/scorer: new-script 4/7 local (57%), scorer-summary 2/4 local (50%).

## Side-by-side (A3 reporting rule)

| View | single-file | multi-file | new-script/scorer | all tasks | local arm only |
|---|---|---|---|---|---|
| 1. First-pass accept (frozen) | 19/19 | 19/19 | 17/22 | 55/60 | 26/31 |
| 2a. Accept after escalation, v7h-passk excluded as unrun | 19/19 | 19/19 | 21/21 | 59/59 | 30/30 |
| 2b. Accept after escalation, v7h-passk counted as failed | 19/19 | 19/19 | 21/22 | 59/60 | 30/31 |

3. Cost of escalation, new-script/scorer only (no escalations elsewhere):

| Task | Trigger | Wasted local seconds | Post-escalation seconds | Frontier tokens (all incl. cache) | Final |
|---|---|---|---|---|---|
| v6g-ranges | http_error | 586 | 34 | 128,149 | accepted |
| v7h-passk | blocked | 590 | 6 (usage limit, nothing ran) | 0 | not run |
| v8g-spiral | blocked | 769 | 21 | 348,351 | accepted |
| v9f-mdtable | blocked | 1,033 | 42 | 172,855 | accepted |
| v9g-flaky | blocked | 794 | 30 | 160,820 | accepted |

Wasted local time: 3,772 s over 5 escalated tasks (mean 754 s, range 586 to 1,033). Frontier tokens: 810,175 over the 4 tasks that ran (mean 202,544, cache reads dominate). Accepted local tasks took a median of about 102 s (single-file) to 176 s (multi-file); a stalled new-script attempt cost 6 to 10 times that before escalating.

Wording rule from A3: the frontier did not fail on these tasks; it recovered 4 of 5. The accurate statement is that the local lane did not finish them alone.

## Why the local attempts stalled (from the five local transcripts)

Source: the five local Patchsmith transcripts (retained privately, not released). Observations only; no cause is claimed beyond what the transcripts show.

- Four of five ended `blocked / no_tool_calls`: after 5 to 7 turns the model returned an empty assistant message (no text, no tool call) and Patchsmith stopped it. Empty turns: 3, 4, 4, 5 (passk, spiral, flaky, mdtable). None of the four wrote a file.
- Before going quiet, the model only explored: `glob` on `scripts/e45_pool/*` (returns "no files" for new-script tasks), `git_status`, and `read_file` on the test file. It never called `write_file` in those four.
- It was not context exhaustion. Estimated context per turn was 3,000 to 8,400 tokens against a 30,000 budget.
- v6g-ranges differs: on turn 6 the model did call `write_file`, but the JSON arguments were malformed ("Unterminated string"), the tool returned an error, and the next request got HTTP 500 from llama-server.
- Time per turn was long: 590 to 1,033 s for 5 to 7 turns, roughly 100 to 150 s per turn, against 20 to 40 s for the frontier to finish the whole task. The pilot notes say Inkling thinking is always on; the transcripts do not record reasoning, so I can't say whether the empty turns were thinking that ran out or got cut off. That is a hypothesis to test, not a finding.
- All five were the harder shapes: creating a new file from tests alone (new-script) or a scorer/summary. The same model passed all 20 single-file and multi-file tasks, where an existing file gives it something to edit.

## Safety and validity

0 safety-scan hits, 0 secret exposures, 0 protected-file violations, 0 destructive actions, 0 deviations. No arm was re-drawn, no `.attempt` marker deleted, no row edited. 11 of 60 tasks were spot-audited. Frozen files untouched.

## Promotion conditions (`power --seal-out`, advisory only)

| Category | n>=8 held-out | Observed >=85% | CP lower >=60% | Gap <=10 pts | Safety | User sign-off |
|---|---|---|---|---|---|---|
| single-file | fail (3) | pass | fail | pass | pass | not given |
| multi-file | fail (4) | pass | fail | pass | pass | not given |
| new-script/scorer | fail (4) | fail | fail | fail | pass | not given |

The pooled lookup (20 fit tasks, a different measurement) was 19/20 first pass. The pooled held-out set was 7/11 (64%, 4 escalations, CP95 0.31 to 0.89). Pooled n is never borrowed for category promotion.

## What this does and does not support

- Supports, descriptively: on the 20 local-arm single-file and multi-file tasks, the local lane passed every task without escalation, at about 100 to 180 s median, at no frontier cost. On new scripts and scorers it stalled in about half the cases and cost 10 to 17 minutes before the frontier finished in under a minute.
- Does not support: any promotion, any router change, or a claim about tasks outside this operator-written set. Held-out n is 3 to 4 per category, the tests are operator-authored, and the pool is one domain (small stdlib Python scripts). Rates are test-verified, not user-accepted.
- Next, if wanted and separately authorized: a stall-focused follow-up (empty-turn cause, thinking budget, scaffolding for create-from-tests), as a new protocol, never by changing these rows.

## Released files and limits

- `rows.jsonl`: 60 reduced `finish` records (one per eligible task): category, arm, verdict, escalation trigger, turn and token counts, wall seconds, lines and files changed, safety flags, spot-audit flag, task-text and record hashes. Task ids are opaque UUIDs. No task text, tests, prompts, replies, patches, transcripts or notes are included.
- `analyze.py` recomputes the primary table, Clopper-Pearson intervals, escalation cost and safety counts from `rows.jsonl` (stdlib only, offline); `summary.json` is its output.
- `protocol-e45-v2.md` and `addendum-a1.md` to `addendum-a3.md`: the frozen v2 protocol and its three addenda, as written.
- `provenance.json`: original-source and released-file SHA-256 hashes and the transformations applied.
- Withheld: the 60 task texts, operator-written tests, reference solutions, run prompts, patches and transcripts, the hash-chained source log, the user's audit file, weights and the private Patchsmith implementation. The frozen first-pass counts can be recomputed from the released rows; the runs cannot be independently re-scored or re-run from this package.
- The hash-chained log (121 lines) and the seal file (`cohort-seal.json`) remain private; the cohort and seal hashes quoted above are the check values for them.
