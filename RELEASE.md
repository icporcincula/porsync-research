# Public evidence release - 2026-11-16

## Included

Nine study groups linked by the website: reports, aggregate results, frozen configurations and selected analysis scripts. E40 includes all 150 trial rows, 90 timing observations and VRAM series. E39 includes the bounded local-validation observations, retrieval prompt, partial MBPP score summary and sample-ID/hash manifest. Historical identifiers remain stable for citation.

## Withheld or unavailable

This is not the complete private archive. Receipt images/text, contract excerpts, third-party datasets, generated benchmark solutions, full model-response traces, private project code and agent transcripts are excluded pending redistribution/privacy review. Later E39 logs exist only on the run machine; exact E40 timing source prompts were not archived. Model weights and runtimes are not supplied. No claim is made that these excluded files cannot ever be published.

The reports retain historical descriptions of full-archive checks; those descriptions do not imply the underlying files are public. Unavailable Markdown links have been replaced with explicit notes. Historical build/status paragraphs describe their original date, not the present website deployment.

## Reproduction boundary

The E40 paired and timing analyses run directly on the included data. Other reporting scripts and E39 diagnostic scripts are method references: they depend on excluded inputs, private implementation modules, local runtimes or machine paths and are not turnkey reproductions. Do not run the E39 diagnostic script without adapting its environment; it initiates local inference. The public package supports inspection of reported aggregates, not independent regeneration of every study or scoring of every raw response.

## Publication review and transformations

An explicit file allowlist was exported from a fixed source revision, without private repository history or uncommitted work. No broad directory mirror was used. Machine-local user/workspace paths were generalized. Text was normalized to UTF-8/LF; E40 analysis input paths were made portable and misleading cold/warm timing labels corrected to first/later. Source and released hashes are recorded in MANIFEST.json. Results were not changed. Raw data exclusions reduce redistribution and privacy exposure; automated secret checks are supplementary, not a guarantee.

## Rights and provenance

This release does not grant rights to excluded datasets, third-party implementations or model weights. No blanket open-source license is asserted over historical artifacts. Consult upstream terms when obtaining inputs independently. Public availability permits inspection; obtain permission before redistribution or reuse where required. Author-created aggregate measurements are distinguished from source datasets by the file inventory and study reports.

## Added 2026-11-16: Patchsmith/Aider exploratory comparison

Reviewed and approved for publication on 2026-11-16. Five curated files add a report, 159 source-hashed trial rows, summary, retrospective configuration and offline analyzer. These summarize completed runs; no new inference occurred. The duplicate Aider result is excluded. Original result hashes are retained per row; patches, prompts, private paths, full logs and task sources are withheld. Counts can be recomputed, but code cannot be independently re-scored from this package. Exact model/server identities and run-time Patchsmith revision are incomplete. This is not B2 or daily-use validation and does not close E39 follow-up. The initial source_revision remains provenance for the original release; new entries explicitly identify uncommitted local sources. Publication includes only these selected artifacts; private logs and code remain excluded.

## E41 Patchsmith v5b vs Aider cross-model comparison - 2026-11-19

Five curated files in `docs/patchsmith/harness-comparison-2026-11-19/`: report, 216 trial rows (Patchsmith v5b and Aider, four local models, 8 held-out fixtures x 3 runs), summary, retrospective configuration and an offline analyzer. Completed runs only; no new inference. Not blind: v5b and the gpt-oss harmony-finish fix were written after seeing failures on these fixtures. Quant and serving flags differ per model. The opencode arm is excluded as a launcher fault. Transcripts, server logs, patches, fixture sources, reference solutions and the private Patchsmith source stay withheld; counts are recomputable, runs are not re-scorable. A blind follow-up on new fixtures (n09-n16) is running and is not part of this release.

## CPU-only eval evidence - November 17 release

User-authorized release of selected CPU-only follow-ups:

- [E10 fault triggers](docs/small-evals/e10-triggers-2026-11-17.md) and [cached replay](docs/small-evals/e10-cached-replay-2026-11-17.md): six injected faults detected, 12 summaries and 6,315 answer/metric checks match. Independent gold validation and equivalent-mutant classification remain.
- [E21 partial Stage B](docs/small-evals/e21-results.md): 13/108 planned trials recorded, all code-containment checks pass; no dtype comparison. Selected synthetic trials and source hashes included.
- [E36 review preparation](docs/small-evals/e36-review-package-2026-11-17.md): blinded review tooling prepared for 200 frozen items; independent human labels remain pending. Website excerpts and predictions are excluded.

Method scripts require excluded private modules or data; they are not turnkey public reproductions. No model calls or GPU/service actions. Only selected reports, synthetic/aggregate observations and method scripts are released; private traces, source datasets and full private input manifests remain excluded. This authorization does not publish the separate E39 or Sprocket drafts. Historical hold wording in the reports is superseded by their dated authorization notes.


## E39/E41 selected publication - 2026-11-19

User authorized publication of the E39 B0/B1/original B2 and separate B2-retry packages, and E41 blind2. Only those selected packages and the first-set report follow-up pointer are added; unrelated local drafts are excluded.

E39 items 1 and 2 remain open: broader plugin-path accounting and actual subscription quota impact, and sufficient host/shadow integration evidence on local-table decisions. Default remains frontier-only; no routing promotion is supported. RAM floor 0 was an authorized accounting deviation, not a recommended threshold or controlled RAM calibration. The cold-start `recent_http400` label came from a synthetic in-memory cooldown initialized at process start, not a real HTTP 400. The retry observed the original five-minute cooldown in the same MCP process.

B0 passed 21/21; B1 passed 36/36 with no local attempts. B1-minus-B0 fixture-balanced mean median overhead was +99,410.5 cache-read tokens, -4,040.9 cache-write tokens, +547.8 output tokens and +13.094 seconds. B2 retry passed 15/15 final independent checks: 13 local successes and two local failures repaired by frontier. One earlier quota-interrupted attempt is archived and excluded, including after its key was rerun. Original B2 smoke/skip and the retry are separate cohorts.

B2-retry-minus-B1 fixture-balanced mean median deltas were -67,376.1 cache-read, -1,186.8 cache-write and -129.3 output tokens, but +306.625 seconds including cooldown and +6.113 seconds after subtracting observed waits. There is no speed win and no promotion conclusion. Fixed CLI context (~25k cache-write and ~92-135k cache-read versus 250-500 task output tokens) can dominate apparent savings. Unweighted token arithmetic is not subscription quota weighting, billed spend or a causal estimate.

E41 blind2 contains 288 saved attempts, separate from n01-n08, tuning, replay and frontier cohorts. Edge0 v5b is not blind; it and the gpt-oss recovery were tuned after earlier failures. The new tasks were held out from that observed tuning, which does not make the intervention blind. Cohorts are never pooled. v6 changes both the completion cap and read-tool policy; unequal budgets and cross-model quant/backend differences prevent a general harness ranking.

Only curated aggregates, outcome/usage rows, configuration, source hashes and offline analysis are released. Private implementation, fixture source, reference solutions (including heldout2_references.json), prompts, patches, transcripts, raw test output and personal paths remain withheld. Counts can be recomputed; generated code cannot be independently rescored from this release. No model runs or API spend were performed for publication.

Original-source hashes and historical transformations are retained. Report authorization banners and follow-up pointers were added; configuration publication labels were refreshed. No numerical results were changed. Source hashes do not certify run-time executable snapshots. Historical hash-drift statements are preparation records; the staged release is verified as a whole before commit.

Selected text files were normalized to LF and trailing line whitespace removed. Original byte hashes remain in the provenance manifest; numerical results are unchanged.

## E39 held-out routing and closeout selected release - 2026-11-21

User-authorized release of four E39 packages: Phase A held-out summary, Phase C (C1), Phase C1b revision 2 and the operational closeout pilot. Each contains curated outcome/usage rows or summaries, configuration where present, an offline `analyze.py` and a README with limits. Original-source hashes are in the working-tree record; released-file hashes are in MANIFEST.json. Withheld: private runners, fixtures, reference solutions, prompts, patches, transcripts, raw test output and machine paths. Not included: the E39 frontier follow-up, the C2a label probe, E42, E43 and Sprocket drafts. No model runs or API spend were performed for this publication.

## E42 completed engine comparison — November 23, 2026

[Report and reproducible saved-label analysis](docs/small-evals/e42-results-2026-11-23/README.md): Invergent's Surogate engine 1.5.15 / stock llama.cpp b11753 correct/h ratio **0.7801 (95% paired item-bootstrap interval 0.7772–0.7830)** on the first 4,520 common synthetic tasks, Qwen3.5-9B Q4_K_M, RTX 5060 Ti 16 GB, WSL2, concurrency one. A supplementary reversed-order 30-minute-per-arm repeat returned **0.7805 (0.7754–0.7855)** on 1,132 common tasks. Accuracy stayed within the frozen two-point overall margin. H2/H3 refuted, H4/H5 supported, H1 not refuted within sampled resources and private log review. Primary VM continuity remains unverified; memory states differed; intervals cover item sampling with timing fixed, not run-to-run uncertainty. Keep llama.cpp as the default for this configuration; no general engine ranking.

Selected publication authorized November 23. The package releases transformed scoring/timing observations, numerical resource series without absolute timestamps, fixed probe observations, saved summaries, window sidecars, curated configuration, provenance and an offline NumPy analyzer. It recomputes aggregates from saved labels, not answer correctness or inference. Prompts, references, full replies, raw logs/telemetry, operational paths, private implementation, weights, binaries and cache files remain withheld. Sidecar row hashes identify withheld originals; MANIFEST hashes identify released files. No upstream assets or blanket third-party license are supplied. No E39/E43 draft is included by this authorization; E39's outstanding follow-ups remain open.

## E43 incomplete compatibility pilot - November 23, 2026

[Selected compatibility record and offline accounting](docs/small-evals/e43-compatibility-2026-11-23/README.md): smaller bases and separate adapters served 32K, but full Stage A remains incomplete. Original Qwen paging stop, all 16 launched smaller-model attempts and the missing final cell are retained. Runtime repairs passed scripted CPU checks; a new 32-probe development design and conditional two-candidate Stage B scope are recorded. No new model trials, scored study, adapter-benefit claim or routing promotion. Withheld private tasks/code/graders/traces prevent independent rescoring. This selected E43 publication supersedes earlier E43 publication holds only for this package; unrelated drafts remain excluded. E39 follow-ups remain open.

## Selected evaluation articles and evidence — November 27, 2026

[Release index](docs/small-evals/publication-2026-11-27/README.md): E47/E49/E50/E51 Inkling pack development sequence; E52/E53/E54/E57 Bonsai eligibility sequence; E55/E56 CPU OCR and matched-DPI rerun; E44 held-out harness comparison. The existing E43 incomplete compatibility package is retained unchanged and linked for its new explanatory article. E29/E31b already have articles. E34 remains user-deferred, E45 excluded, E32 paused, E46/E48 without selected results. E39 outstanding follow-ups remain open.

E54 not_advance becomes E57 advance on a fresh pool; advance means evaluation eligibility, not accuracy superiority or production approval. The E57 accuracy interval -3.33 to +8.89 points includes zero. Two administrative restarts and excluded partial compute are disclosed. E51 did not reproduce the earlier apparent speed advantage. E56 dpi_robust is same-sample evidence, not fresh validation. E43 Stage A remains incomplete and Stage B unrun.

Only selected reports, configurations, summaries, analysis and transformed outcome/timing rows are released. Original-source hashes and transformations are recorded in the package PROVENANCE.json; root MANIFEST.json records released bytes. Absolute machine paths are redacted; unavailable relative links become private-source notes. Private tasks, hidden tests, references, generated code, test output, raw replies/transcripts/logs, operational timestamps, credentials, personal information, weights and private implementation are withheld. Saved labels cannot be independently rescored. E55/E56 publish aggregate summaries and scoring method only; third-party pages, labels and OCR text remain withheld (FUNSD terms unconfirmed). OCRia-nano-1 by LlamaIndex is credited with original model link and license copy, rechecked November 27 for research publication; no weights or model modifications are distributed. No blanket third-party license or endorsement is implied. No new model runs, API spend, server/GPU actions or inference reproduction.

Run the release package's E47/E49/E50/E51/E52/E53/E54/E57/E44 analyze.py scripts with Python 3 and no arguments. E52/E54/E57 output matches the adjacent summary.json. E43's existing analyzer verifies development accounting. OCR aggregate-only release does not support independent full bootstrap/scoring reproduction. This authorization supersedes historical holds only for the selected package and does not release unrelated local drafts.

E44 publication correction: the historical prose total Aider 9/24 was an arithmetic error. Its table and saved green rows agree on **10/24 (41.7%; exact descriptive 95% interval 22.1–63.4%)**, with 14 misses. Original text/rows remain intact; the appended report erratum and public analyzer disclose/reproduce the correction. No patch rescoring or model rerun; five fixture wins, zero losses and three ties, p=0.0625, are unchanged.

## E45 v2 local-lane field trial — November 24, 2026

[Package](docs/small-evals/e45-v2-2026-11-24/report.md): can a local model (Inkling 2 Mini IQ3_XXS through Patchsmith v5b) take small coding tasks first, with a one-way escalation to a frontier arm, across 60 operator-authored tasks? Verdict rule `auto-verdict-v1`: a task counts as **auto-accepted (test-verified)**, not user-accepted. **Local first pass 26 of 31 (84%; exact 95% interval 66.3% to 94.5%); frontier arm 29 of 29.** Single-file and multi-file tasks passed locally 10 of 10 each (interval 69.2% to 100%); new-script and scorer-summary tasks 6 of 11 (interval 23.4% to 83.3%). All 5 local failures were escalations: 4 stopped on empty assistant turns after only exploring (no file written, context far below the limit) and 1 on a malformed write call followed by a server HTTP 500; the frontier recovered 4 and did not run on the fifth (usage limit). Local time wasted before escalation: 3,772 s. No category meets the promotion conditions (held-out n is 3 to 4 per category) and the router is unchanged. Tests are operator-written and one domain (small stdlib Python scripts), so a high rate can mean weak tests; 11 of 60 tasks were spot-audited. The stall cause (thinking running out, or not) is a hypothesis, not a finding. Rows are reduced; tasks, tests, patches and transcripts are withheld. E39 follow-ups unchanged.

## E59 model-driven context management calibration — November 30, 2026

[Package](docs/small-evals/e59-2026-11-30/report.md): does giving Bonsai 2.5 a model-driven context API (collapse and retrieve tools, a usage line, an 85% notice) beat Patchsmith v5's harness elision at a budget where compaction binds? **Not testable.** Only unscored calibration ran (669 attempts, nine runs, 32K and 64K servers, five pools, budgets 2,000 to 48,000); no scored arm was started. No full pool met the pre-declared rule (B below 0.70 and A minus B at least 0.20); one 4-task pilot cell did nominally and its 12-task replication did not. Tight budgets fail by reply truncation, which neither arm addresses; with headroom both arms succeed. A padded system prompt made compaction bind, and the harness elision then hurt: at 48,000, 0 of 12 (all loop stops after the model re-read stubbed files) against 12 of 12 with no management. Arm C made **zero** collapse or retrieve calls in all 36 attempts (`api_not_used`), so its 12 of 12 at 48,000 reflects only the absence of the elision. One model, quantization, runtime and harness; synthetic tasks; calibration budgets were extended after seeing results (disclosed). Rows are reduced; tasks, hidden tests and transcripts are withheld. E39 follow-ups unchanged.

## E58 planner-brief evaluation — November 27, 2026

[Package](docs/small-evals/e58-2026-11-27/report.md): does a frontier planner brief lift Bonsai 2.5 through frozen Patchsmith v5? 32 authored tasks, arms A (task text), P1 (claude-sonnet-5-5 brief) and P2 (gpt-6.1-sol brief), two repeats, six blocks, all completed. **No contrast shows a detectable pass-rate effect.** P1 vs A +0.050 (95% interval 0.000 to 0.125, 20 tasks); P2 vs A +0.078 (−0.016 to 0.188, 32 tasks); P2 vs P1 on the 20-task intersection −0.075 (−0.200 to 0.000). P1 ran only the 20 tasks where Sonnet's brief met the 550-word cap (12 rejected, not regenerated), so P1 and A task sets differ. P2's full-set gain disappears on the shared 20 tasks.

A small Hermes delivery check (no performance claim) called the installed `patchsmith` plugin handlers directly: 3 of 5 tasks delivered through route mode plus `apply_patch` and passed the hidden suite, one escalated on a loop, one on low free RAM. Findings: the plugin manifest omits three registered tools; the default router mode never uses the local model; a cold router escalates until it has health history. **Addendum A1:** Hermes v0.23.0 requires a model with at least 64K context, the pinned Bonsai server serves 32K, so the first Hermes attempt failed. **A1 follow-up (2026-11-28):** with Bonsai restarted at 65,536 context for the check only (unfrozen deviation), Hermes chose and called the tool correctly on every attempt; after finding that Hermes does not forward process environment to plugins and fixing a test-command quoting fault, 4 of 5 tasks were delivered through Hermes and passed the hidden suite (meteorite looped). Five attempts kept in `phase2/a1/`; delivery only, no performance claim.

Released: report, configuration, reduced outcome/timing rows in the E57 schema, brief hashes/word counts/timings, stop records, summary, portable `analyze.py` (reproduces `summary.json` byte-identically) and `provenance.json` with original-source hashes and transformations. Withheld: tasks, hidden tests, references, planner brief text, replies, patches, transcripts, logs, weights and private implementation. Saved labels cannot be independently rescored. E39 follow-ups remain open. No paid API, new model run or website change in this release.
