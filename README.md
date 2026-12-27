2026-12-27 - [Vision reviewers, second batch](docs/small-evals/vision-review-2026-12-26/README.md). With thinking on, no small model matched Qwen4 (13/16). Qwen3.5-9B named 2/16 in its defects list and 11/16 counting its reason text (exploratory). Fresh shots are next. E39 remains open.

2026-12-27 - [Exact-grade trusted recovery repeat](docs/small-evals/trusted-recovery-repeat-2026-12-27/README.md). 150 retained attempts over 50 previously used cases; withheld upstream-test conformance only. Gate returned 6 failing patches vs 14 for stock, both 35 passing; recovery added no passing returns and returned 10 failing (that increase is fragile). Known grade mismatches, prior exposure and incomplete independent review remain explicit. No product/default change. E39 remains open.

2026-12-27 - [Original-protocol conformance repeat](docs/small-evals/trusted-recovery-preparation-2026-12-26/preflight-2026-12-27.md). Interpretation resolved: retain the frozen grade as withheld upstream-test conformance, with known mismatches and prior case exposure. All 50 new shared briefs are sealed; serial repair collection is in progress with a documented memory-recovery amendment. In progress, no result or default change. E39 remains open.

2026-12-27 - [Trusted recovery original-protocol preflight](docs/small-evals/trusted-recovery-preparation-2026-12-26/preflight-2026-12-27.md). No new inference. Docker and memory recovered; the pinned restricted image passes a smoke check. Second review found two grades requiring details absent from their issue packets; issue-level correctness is not approved. Scoring interpretation remains unresolved. Any original-settings run would reuse cases already run in a changed-settings follow-up. No new results. E39 remains open.

2026-12-27 - [Would an adjacent check have caught the wrong patches?](docs/small-evals/patchsmith-adjacent-check-2026-12-27/README.md) One adjacent edge case per bug, written from the issue alone, caught 1 of 22 distinct wrong patches that had passed the reproducer, on the nine bugs every mode got wrong. Two of those nine labels are doubtful, because the upstream tests want details the issue never states. On 18 fresh bugs, 12 ended with two valid checks. No model was run and no default has been changed. E39 remains open.

2026-12-27 - [Verification gate follow-ups](docs/small-evals/patchsmith-gate-followups-2026-12-27/README.md). Showing the failed check and allowing one retry released 2 correct and 15 wrong patches over 43 retries on reused synthetic tasks. On 50 real bugs the gate cut wrong patches from 18 to 11 and kept all 31 correct ones; nine cases produced wrong patches in all three modes. 25 missing briefs in the earlier study were over a word limit. No default has been changed. E39 remains open.

2026-12-26 - [Patchsmith verification gate, off vs on](docs/small-evals/patchsmith-gate-off-on-2026-12-26/README.md). Over 40 synthetic tasks and 3 repeats, wrong patches handed over fell from 81 to 61 of 120 runs with the gate on. Correct patches went from 24 to 29. The frozen rule counts this as fewer false acceptances without material loss. 61 of 90 gated patches were still wrong, and the reduction was not shown on the 24 tasks without a prior topic. No default has been changed. E39 remains open.

2026-12-26 - [Trusted verification and recovery: preparation](docs/small-evals/trusted-recovery-preparation-2026-12-26/README.md). 50 cases and the harness are frozen and checked offline with scripted replies. No model has run; there is no result.

2026-12-26 - [Three more vision reviewers](docs/small-evals/vision-review-2026-12-26/README.md). Qwen3.5-4B named 5/16 target defects, Qwen3-VL-8B 2/16 and Gemma 3 4B 1/16. Archived Qwen4 named 12/16. E39 remains open.

2026-12-26 - [Small vision reviewer](docs/small-evals/vision-review-2026-12-26/README.md). The 4B model flagged one of 16 target defects with the production prompt. Qwen4 flagged 12. Keep manual review. E39 remains open.

2026-12-22 - [Gemma vs Qwen in pi + Patchsmith](docs/small-evals/gemma-qwen-pi-patchsmith-2026-12-22/README.md). Gemma 4 26B verified 19 of 30 attempts and Qwen4 35B 21 of 30 in pi + Patchsmith on 15 previously used repository tasks, two repeats each. A 2-task lead is under the frozen 4-task margin, so the models count as level on quality and the frozen rule picks Qwen on time: 97 against 244 seconds of attempt time per verified task. Neither model reached 12 of 15 in either repeat. The fixes were chosen after reading Gemma failures on these tasks. No default has been changed.

2026-12-22 - [Corrected Gemma repository run: rule not met](docs/small-evals/gemma-pi-patchsmith-2026-12-22/README.md). The corrected Gemma-only pi and Patchsmith setup did not meet its preset rule. It verified 8 of 15 tasks in the first repeat and 7 of 15 in the second, against a minimum of 12 in each. No applied change went outside the named files. Gemma alone is not sufficient, under this rule, to skip the Qwen comparison. No Qwen run was made. No default change. E80 stays stopped and E39 remains open.

2026-12-22 - [Corrected Gemma run interrupted, resume rule recorded](docs/small-evals/gemma-pi-patchsmith-2026-12-22/README.md). The corrected Gemma-only run was interrupted after 8 of 30 attempts, when the driver and server ended with the agent session that had launched them. The cause is inferred from timing. Attempt 9 was cut off while pi was writing its brief and had no recorded outcome. It will run again from zero. The 8 finished rows are kept unchanged and are not rerun. The protocol and the practical rule are unchanged. Results are pending.

2026-12-22 - [Corrected Gemma repository run started](docs/small-evals/gemma-pi-patchsmith-2026-12-22/README.md). A corrected Gemma-only pi and Patchsmith run has started from zero on the same 15 qualified tasks, two repeats each. Patchsmith now refuses writes outside the named files and needs a net edit there before it can finish. A complete brief returned as a message is accepted and labeled. Results are pending. The earlier stopped run stays on record. No Qwen run or default change. E80 stays stopped and E39 remains open.

2026-12-22 - [Gemma repository pilot stopped](docs/small-evals/gemma-pi-patchsmith-2026-12-22/README.md). The Gemma-only pi and Patchsmith run stopped on a scope violation after two of 30 attempts. One brief was missing on disk. The other led to a reproduction script with no fix. Patchsmith reported success, but the upstream regression failed. The setup missed the practical gate. There is no model accuracy estimate. No Qwen run or default change. E80 stays stopped and E39 remains open.

2026-12-22 - [Gemma pi and Patchsmith pilot](docs/small-evals/gemma-pi-patchsmith-2026-12-22/README.md). Gemma 4 26B is writing pi briefs and implementing them through Patchsmith v5. Fifteen of 20 historical tasks qualified for two repeats. Five failed the original visible checks with upstream fixes. Final scores are pending. Qwen and E80 stay off. Defaults are unchanged and E39 remains open.

2026-12-21 - [Gemma speculative decoding results](docs/small-evals/gemma-speculation-2026-12-21/README.md) - Both settings passed 41/48. Drafting delivered 47.6% more passes per operational hour on 24 historical problems. Scoring complete. Defaults unchanged and E39 remains open.

2026-12-21 - [Gemma speculation scoring blocker](docs/small-evals/gemma-speculation-2026-12-21/README.md): all96 inference attempts complete; zero candidate scores. New scoring guard mistook reused PID for original driver; NEW STOP preserved, no relaunch. Exact control output present, no success receipt. Reduced inference accounting only; GG deferred, defaults unchanged, E39 unresolved.

2026-12-21 ? [Gemma speculation](docs/small-evals/gemma-speculation-2026-12-21/README.md): authorized original STOP archive,16offlinechecks,matched off/on qualification passed; protocol frozen and96Gemma-only attempts running,unscored. No result claim; GG deferred,defaults unchanged,E39 unresolved.

2026-12-21 — [Gemma speculation qualification STOP](docs/small-evals/gemma-speculation-2026-12-21/README.md): one excluded off smoke, zero scored measurements; active-engine conflict before on. STOP preserved, no recovery. On fit/activation and GG validation pending; defaults unchanged.

2026-12-21 — [Gemma-only speculation preparation](docs/small-evals/gemma-speculation-2026-12-21/README.md): comparison article live-verified;96-attempt restricted schedule prepared, both GPU-plan queries saved. Zero new inference; activation,runner and freeze pending. GG repository validation follows; defaults unchanged.

2026-12-21 — [Basalt09 comparison closeout](docs/small-evals/basalt09-fresh-2026-12-19/closeout875.md): two paired repeats274/350vs210/350;G3supplementary134/175;post-results shortening,875scored,permanentSTOP. Article and subsequent Gemma studies pending. E39 follow-up unresolved.

2026-12-21 - [Basalt09 revised scope](docs/small-evals/basalt09-fresh-2026-12-19/README.md). Two paired repeats after reviewing results and RAM use. Gemma repeat 3 is supplementary. Qwen repeat 3 is cancelled.

2026-12-21 - [Fresh Basalt09 Gemma repeat2](docs/small-evals/basalt09-fresh-2026-12-19/README.md):138/175;710saved/700scored at06:31; G3 generating, final1050 pending. Two capped outputs/syntax106 retained; prior interruptions and limitations preserved. E39 unresolved.

2026-12-20 - [Fresh Basalt09 Qwen repeat2](docs/small-evals/basalt09-fresh-2026-12-19/README.md):108/175;536 saved/525 scored at22:21. Three frozen extraction misses retained and failed. Gemma2 generating; final1050 pending. Interruptions and completed-request throughput limits retained; E39 unresolved.

2026-12-20 - [Fresh Basalt09 interruption recovery](docs/small-evals/basalt09-fresh-2026-12-19/README.md):490 saved/350 scored at21:02; two interrupted requests reconciled and resumed under authorization, discarded partial work excluded from completed throughput. Three frozen extraction misses retained; final1050 pending. E39 unresolved.

2026-12-20 - [Fresh Basalt09 paired gate](docs/small-evals/basalt09-fresh-2026-12-19/README.md):350 scored, Gemma136/175,Qwen102/175; overlap98both/38G-only/4Q-only/35neither. Reviewed and authorized unchanged repeats; final1050 pending. E39 unresolved.

2026-12-20 - [Fresh Basalt09 scoring resume](docs/small-evals/basalt09-fresh-2026-12-19/README.md): Gemma repeat1 136/175 (77.71%); control matched, Qwen repeat1 advancing. Guard repaired through versioned amendment; frozen sources/checkpoint preserved. Paired review350 pending; E39 unresolved.

2026-12-20 - [Fresh Basalt09 new STOP](docs/small-evals/basalt09-fresh-2026-12-19/README.md): 175/1050 saved, zero scored; scoring/inference guard assertion before Docker controls. New STOP preserved; run paused, follow-up disabled. Accuracy/overlap pending. E39 unresolved.

2026-12-20 - [Fresh Basalt09 progress](docs/small-evals/basalt09-fresh-2026-12-19/README.md): 162/1050 saved, zero scored; Gemma only, four capped outputs, four syntax failures. First-pair review pending; no comparison claim. E39 follow-ups unresolved.

2026-12-19 - [Fresh Basalt09 corrected profile](docs/small-evals/basalt09-fresh-2026-12-19/README.md): generation verified after authorized technical STOP archive; 1/1050 at snapshot, unscored. Gemma fixed 2700 experts, Qwen verified 7000. E39 follow-ups unchanged.

2026-12-19 - [Fresh Basalt v0.9.0 comparison](docs/small-evals/basalt09-fresh-2026-12-19/README.md): paused at Gemma startup, unsupported swap flag and cache-unit correction; 0/1050 generations, no scores. Prior 488 attempts separate. E39 follow-ups unresolved.

2026-12-19 - [Scored Qwen4 pilot on Basalt v0.9.0](docs/small-evals/e20-livecodebench/pilot09.md). Qwen4 returned code on all six selected prompts and passed three, including one of three prior truncations. One earlier pass was lost. Study stopped at 488/1,050. E39 follow-ups unchanged.

2026-12-19 - [Basalt v0.9.0 Qwen4 replay and speed](docs/small-evals/e20-livecodebench/basalt09.md). On six prompts, reproducible mode with swaps off and a fixed expert cache matched 24/24 restart comparisons at about 16% lower median decode speed than default scheduling. Study stopped at 488/1,050. E39 follow-ups unchanged.

2026-12-19 - [Qwen4 answer reserve and replay](docs/small-evals/e20-livecodebench/replay.md). The 8,192-token answer reserve was verified. With reproducible mode and expert swaps disabled, all 12 short repeat pairs and 18 restart comparisons matched across six prompts. Study stopped at 488/1,050. E39 follow-ups unchanged.

2026-12-19 - [Qwen4 budget, drafting and cache diagnostic](docs/small-evals/e20-livecodebench/ab6.md). The paired run stopped at 488/1,050. Qwen returned no code on 94/313 attempts. Six selected problems tested separately. No full comparison score. E39 follow-ups unchanged.

2026-12-19 — [Blind prediction independent follow-up](docs/small-evals/blind-prediction-2026-12-19/FOLLOWUP.md): 36 completed; returned repairs 12/12 stock, 9/12 generated, 3/12 verified. Separate zero-start admission failure preserved. Offline owner audit; reduced evidence only. E39 unresolved.

2026-12-19 - Blind prediction diagnostic addendum: 36 time/count-matched RAM-guard stops and zero-generation cancellations; no request-ID join. Independent synthetic probe excluded from scores; outcomes unchanged, no quality claim. Reduced diagnostic data only; E39 follow-ups unchanged.

2026-12-19 - [Blind prediction frozen study](docs/small-evals/blind-prediction-2026-12-19/README.md): all 36 first requests failed HTTP 500; 12 scheduled slots per arm retained. No quality or causal inference; reduced offline accounting only. E39 follow-ups unchanged.

2026-12-18 - [Generated-case matched benchmark](docs/small-evals/generated-case-matched-2026-12-18/README.md): 12 new tasks, 24 slots, frozen before scoring. Stock v5 candidate 11/12, returned 11/12, 1 false completion; fixed generated gate candidate 10/12, returned 8/12, 0 false completions. 8/12 final generated cases valid; invalid expectations caused 2 wrongful blocks and 1 error. Exploratory, no superiority claim. [Pilot audit](docs/small-evals/generated-case-pilot-2026-12-18/AUDIT.md): harness newline/encoding defects and source-code cases explained the pilot blocks.

2026-12-18 - [Generated-case pilot](docs/small-evals/generated-case-pilot-2026-12-18/README.md): 20 slots, stock candidate 8/10 and returned 8/10; generated candidate 7/10 and returned 3/10. Small synthetic pilot; no superiority claim.

# Porsync Research

2026-12-18 - [E80 completion audit](docs/small-evals/e80-continuation/README.md#completion-audit-18-december-2026). Of 128 local completions that failed grading, 123 finished automatically and five explicitly. Only one had an empty patch. Includes an offline counter. No new runs or changes to scoring.

2026-12-18 - [E80 holdout v1 results](docs/small-evals/e80-continuation/README.md#holdout-v1-results-18-december-2026). 40 unseen Django tasks, 360 continuations, each graded twice. Stock v5 passed 33/119, summary 39/120 and summary plus automatic retrieval 35/120. Primary contrast, retrieval minus v5: +0.017 (95% bootstrap −0.033 to +0.067). Secondary, retrieval minus summary: −0.033 (−0.100 to +0.033). Neither supported. Exploratory summary minus v5: +0.050 (−0.008 to +0.108). Fourteen tasks separate the arms. Reduced results only.

2026-12-18 - [Qwen4 answer reserve diagnostic](docs/small-evals/e20-livecodebench/diag15.md). All 20 retries on ten previous truncations returned code. One passed. Main comparison paused at 273/1,050 generations.

2026-12-17 - [Drama 3 voice tuning pilot](docs/small-evals/drama3-voice/README.md). Four conditions, eight lines and two seeds. All 64 takes scored. Reduced rows available. Blind listening pending. No setting selected. Voice data stays private.

2026-12-17 · [Gemma 4 26B A4B versus Qwen4 35B A3B on Basalt, reasoning on: protocol](docs/small-evals/e20-livecodebench/basalt-reasoning.md). Original protocol. See the December 18 pause and diagnostic above.

2026-12-17 - [LiveCodeBench clarification](docs/small-evals/e20-livecodebench/faceoff.md). Qwen hit the output cap on 36 of 73 hard misses. One of 37 capped hard answers passed. Scores unchanged.

## 2026-12-17 - Qwen4 35B A3B versus Gemma 4 E4B on LiveCodeBench v6

[Results, reduced rows and offline analysis](docs/small-evals/e20-livecodebench/faceoff.md#results-december-17-2026). One attempt per problem on the 175 v6 additions, RTX 5060 Ti 16 GB, llama.cpp e339c7d, reasoning off. Gemma 4 E4B Q4_K_M 78/175 (hard 14/80), Qwen4 35B A3B UD-IQ2_XXS 70/175 (hard 7/80). 32 disagreements, exact McNemar p = 0.215. Qwen hit the 8,192 token cap on 50 problems, Gemma on 8. Qwen fit only with its 11 GiB per-layer embedding table in system RAM. Top_k came from each file's metadata (64 against 20). Not comparable with the 21/44 and 22/46 claim, which gives no problem IDs. Released: per-problem rows by ordinal, analyzer, provenance and hashes. Withheld: problem text, IDs, generated code, logs, weights and drivers. E39 follow-ups remain open.

## 2026-12-16 - E20 LiveCodeBench overlap

[Paired October verdicts and offline analysis](docs/small-evals/e20-livecodebench/README.md). Gemma 4 12B and GPT-OSS 20B each passed 35/52 medium tasks, sharing 28. The 119/175 union assumes perfect selection. No new model runs. E39 follow-ups remain open.

## 2026-12-16 - E80 holdout protocol frozen (not run)

[Frozen protocol, manifest and analyzer](docs/small-evals/e80-continuation/holdout-protocol.md), published before any holdout run: 40 unseen Django tasks, stock v5 versus summary versus summary plus automatic retrieval, three draws each (360 continuations), primary contrast summary plus retrieval minus v5. No results yet. E39 follow-ups remain open.

## 2026-12-16 - E80 development round 3 run (seen tasks, exploratory)

[Results section, reduced results and offline analyzer](docs/small-evals/e80-continuation/README.md#development-round-3-results-16-december-2026). Five previously seen Django tasks, six continuation arms with three draws each: all 90 continuations ran and were graded twice with identical verdicts. Passes: full history 1/15, stock v5 3/15, Foldback 3/15, summary 4/15, summary plus automatic retrieval 6/15, summary plus recall tool 3/15. Development contrast (summary plus retrieval minus v5, paired by task) +0.20, 2 wins, 0 losses, 3 ties, 95% bootstrap 0.00 to 0.47; +0.08 without the one task that depends on a mid-run leak-scan correction. Repeated compaction removed the budget floor effect (full history stopped on budget in 12 of 15 draws, rebuild arms in none). Five deviations are recorded, all before grading. Not frozen, not scored, no holdout ID used. E39 follow-ups remain open.

## 2026-12-16 - E80 development round 3 set up (planned, not run)

[Planned protocol and manifest](docs/small-evals/e80-continuation/README.md#development-round-3-planned-16-december-2026). Five previously seen Django tasks, six arms with three draws each (at most 90 continuations), and repeated compaction rebuilt from each branch's raw history. Holdout and unknown IDs are refused before any work. Offline scripted tests and dry runs only. No model, container or scored run, and nothing frozen. E39 follow-ups remain open.

## 2026-12-16 - E80 checkpoint and replay check

[Milestone report and reduced accounting](docs/small-evals/e80-continuation/README.md#development-milestone-2-16-december-2026). One previously seen Django task, harness validation only, with no holdout runs and no scores. An unfinished checkpoint was captured at the first real Patchsmith v5 elision and restored with matching hashes for six contexts. An offline replay matched an uninterrupted run byte for byte. No hidden-data hits were found, and grading repeated identically. All six continuations stopped on budget within 2 to 6 turns, so no contrast is possible yet. Blockers are listed. E39 follow-ups remain open.

## 2026-12-16 - Patchsmith on real maintenance changes

[Report, reduced results and offline analysis](docs/small-evals/patchsmith-whole-repo-2026-12-16/README.md). Twenty validated upstream fixes from Click, Rich and Marshmallow, 60 matched attempts on one local model with shared briefs and file hints. Upstream tests plus suite: native Patchsmith 11/20, Patchsmith with the Aider whole-file adapter 8/20, direct Aider 8/20. Five reference fixes failed the trusted visible check, disclosed with a post-hoc 15-case table. Single exploratory run; human acceptance review not started.

## 2026-12-15 - Millie expert lookahead in Basalt

[Corrected diagnostic and offline checks](docs/small-evals/millie-router/README.md). Four prompts gave a median +0.156% speed change. Two paired audits showed more prediction matches. Low draft acceptance limits transfer to serving. Closed without adoption. Only selected metrics and provenance released. E39 follow-ups remain open.

## 2026-12-15 - E79 ? Retrieval and question wording

[Report and offline analysis](docs/small-evals/e79-lexical/README.md). All 10,080 calls scored on 40 reused synthetic logs. Keywords alone tied digest plus keywords at 200/200 on original explicit questions. With shared words removed by design, summary plus embeddings led full history 191?158 for described topics and trailed 180?188 without a topic. Synthetic recall closed. [E80 development pilot](docs/small-evals/e80-continuation/README.md) reached elision only after passing existing tests. No scored continuation runs. E39 follow-ups remain open.

## 2026-12-15 - Patchsmith repair pilot and research close-outs

[Report, reduced results and offline checks](docs/small-evals/patchsmith-repair-2026-12-15/README.md). Twenty seeded repairs across three Python libraries, with direct Aider and Aider via MCP. Separate archived Sprocket retry and router subset accounting. Human acceptance, natural fault recovery and calibration remain open.

## 2026-12-15 - E78 · Foldback and long summaries

[Study and offline analysis](docs/small-evals/e78-foldback/README.md). One Qwen3.5-9B worker on 40 reused synthetic logs, six questions per log and nine conditions. Correct answers across the same questions included full history 211/240, long summary 189/240, long digest 130/240, digest plus brief 196/240, digest plus keyword matching 210/240. Selected scores, hashes and configuration only. Raw text and third-party code excluded. E39 follow-ups remain open.

## 2026-12-13 - Who writes the brief? SWE-bench Verified Django, five arms

[Selected package](docs/small-evals/swebench-brief-authors-2026-12-13/README.md): one exploratory run, 27 valid Django tasks x 5 arms, Qwen4-35B-A3B on Basalt v0.7.0 under Patchsmith v5 (30 turns, 30,000-token input budget); brief appended to the implementer prompt. Passed of 27: no brief 11, Qwen4 self-brief 16, Astra 18, Sol 14, Opus 5.5 21. Exact sign tests, uncorrected: Opus vs none 11-1 (p=0.0063), Astra vs none 8-1 (p=0.039), self vs none 8-3 (p=0.23), Sol vs none 5-2 (p=0.45), Opus vs Sol 7-0 (p=0.016), Opus vs Astra 4-1 (p=0.38). Lexical gold-patch check: no code fences in any arm; one-line verbatim gold snippets in 6 Opus, 1 Astra, 0 Sol briefs; Opus lead held on the 21 tasks without a hit (10/13/16/13/18 for none/self/Astra/Sol/Opus). Opus briefs were the most prescriptive, so the lead measures a specific brief, not diagnosis from a vague one. Disclosed: simplified non-official scoring, single run, small n, authors ran as delegated sessions not literal CLIs, 3 invalid tasks excluded, DeepSeek/MiMo arms dropped (free tier capped). Reduced rows, analysis, offline analyzer and original hashes released; briefs, patches, test output and transcripts private. No paid API spend. Added 2026-12-13: a sixth, vague-brief arm (same Opus author, diagnosis only, no function or class names): 13/27, vs none 6-4 (p=0.75), vs the specific Opus brief 2-10 (p=0.039), uncorrected; briefs concept-level, not blind; one run. E39 follow-ups remain open.

## 2026-12-12 - pi brief versus no brief on two harder pools (t74x and t75x)

[Selected package](docs/small-evals/brief-harder-pool-2026-12-12/README.md): two unnumbered private development evals, each 60 tasks x 3 repeats x 2 arms (360 attempts per pool), Qwen4-35B-A3B on Basalt v0.7.0 under Patchsmith v5 (30 turns, 30,000-token input budget), arm N no brief against arm P a brief written per attempt by pi 1.9.0. On t74x, a pool that proved easy, the brief lifted success from 113 to 129 of 180 (P minus N +0.089, 95% interval -0.006 to +0.183). On t75x, a harder pool, it lifted success from 60 to 86 of 180 (+0.144, +0.061 to +0.228), concentrated on the hard tier (+0.175, +0.079 to +0.278); the mid tier lift was not distinguishable from zero (+0.074, -0.093 to +0.241). The two overall intervals overlap, so the data are consistent with a larger lift when the no-brief rate is lower but do not establish it. Reduced rows, both frozen run plans, the saved analysis, an offline analyzer (task-clustered paired bootstrap, seed 7302) and original hashes are released; task text, hidden tests, briefs, patches, transcripts and the unscored calibration runs stay private. Descriptive only, no claim rule, no study ID; one author per pool (a GPT model), one model on one machine; one half-started t74x attempt was cleared and rerun once (disclosed). No new model/GPU/API use in preparation. E39 unresolved follow-ups remain open.

## 2026-12-11 - Reconciled E74, E76 and completed E66; E75 withheld

The selected [E74 speculative-decoding package](docs/small-evals/spec-decoding-2026-12-10/README.md), [E76 harness-budget package](docs/small-evals/context-budget-2026-12-11/README.md) and [completed E66 Stage B package](docs/small-evals/e66-stage-b-2026-12-11/README.md) were already published at 2e54b8d, 7f9c9d6 and 111965a respectively, with E66 cap clarification 56448b3. This reconciliation adds no observations or numerical changes. The selected reduced rows, configurations, analyzers, incomplete-run/exclusion disclosures and original-source provenance remain intact. Offline package analyses and released hashes are checked again for this release.

E74 is one model/engine and known pack with two repeats and reused briefs; E76 leaves the 30,000-token default unchanged on short tasks, retaining the B60 timeout; E66 retains all valid capped/server-flagged attempts and excludes the earlier base-harness rows from v5. The packages support saved-label analysis, not independent patch rescoring or model reproduction. Tasks, hidden tests, briefs, patches, transcripts, raw logs, private code, weights and binaries remain withheld. No third-party model or benchmark material is added.

E75 remains an explicitly unscored development pilot with no public comparative claim; it is not released. Private VRAM-allocation and streaming-KV screens are excluded entirely. No study ID is assigned to them. Atlas was skipped and never tested. E39's unresolved follow-ups remain open. No new inference, GPU use or server action was performed.


## 2026-12-11 - E66 Stage B completed: FreeHand versus Patchsmith v5

[Selected package](docs/small-evals/e66-stage-b-2026-12-11/README.md): one run, 32 tasks x 2 repeats x 2 harnesses x 2 models (256 attempts, all recorded), Microsoft FreeHand against Patchsmith v5 (30 turns, 30,000-token input budget) on Inkling 2 Mini and Ternary Bonsai 2.5 27B. FreeHand passed 45 vs 35 of 64 on Inkling (difference +0.156, interval 0.000 to +0.313) and 46 vs 13 of 64 on Bonsai (+0.516, +0.344 to +0.672), so it is non-inferior to v5 on success for both models and numerically ahead, but slower per success (throughput ratio 0.70 and 0.19); the frozen efficiency rule is not met, label `inconclusive` for both, no efficiency claim. Patchsmith v5 on Bonsai mostly stopped early. This completes the study stopped in [the 2026-12-08 package](docs/small-evals/e66-2026-12-08/README.md), which stays as the historical record; its 128 base-harness Patchsmith rows are not analysed as v5. Reduced rows, the saved analysis, the frozen analyzer, the freeze record with amendments and original hashes are released; task text, hidden tests, transcripts and raw logs stay private. One pool, two repeats, different server settings per model, Patchsmith's own client sampling (temperature 0, thinking off) unlike E52's wrapper, no human label audit; a deleted model file delayed the v5 arm and was restored from the pinned URL with a matching hash. No new model/GPU/API use in preparation. E39 unresolved follow-ups remain open.

## 2026-12-11 - harness input budget study release

[Selected package](docs/small-evals/context-budget-2026-12-11/README.md): one run, Qwen4-35B-A3B on Basalt v0.7.0, 72 tasks x 2 repeats x 4 arms (576 attempts), Patchsmith v5 input budget of 8,000, 16,000, 30,000 (the default) and 60,000 tokens, same weights, same 131,072-token server, same frozen pi briefs. All four arms were level: 73, 72, 70 and 72 of 144 verified passes (arm minus B30: B8 +0.021, interval 0.000 to +0.049; B16 +0.014, -0.014 to +0.042; B60 +0.014, 0.000 to +0.035), median 8.4 to 8.5 s per attempt, and no context-budget stop at any budget. B8 and B16 are non-inferior to B30 with no practical time saving; B60 is not shown superior; no change to the default is recommended. The budget rarely binds on these short tasks (median peak prompt about 5,000 tokens), so B16, B30 and B60 behave identically in practice and only B8 compacted old tool output (70 of 144 attempts). Reduced rows, phase timings, the frozen plan, the saved analysis, an offline analyzer and original hashes are released; task text, hidden tests, briefs, patches and transcripts stay private. One engine, one model, one harness; budgets below 8,000 tokens, retrieval or oracle-evidence arms and a smaller server context were not tested; two frozen-plan label slips (a stale pool string, the pi version) and a logging-only change to Patchsmith made before the freeze are disclosed; one B60 attempt timed out and counts as a failure. No new model/GPU/API use in preparation. E39 unresolved follow-ups remain open.

## 2026-12-10 - speculative decoding study release

[Selected package](docs/small-evals/spec-decoding-2026-12-10/README.md): one run, Qwen4-35B-A3B on Basalt v0.7.0, 72 tasks x 2 repeats x 2 arms (288 attempts), default drafting (MTP, window 8) versus `--spec 0`, same weights, same frozen briefs, same implementer (Patchsmith v5), one request at a time. Drafting gave 1.29x the verified passes per task-hour (95% interval 1.17 to 1.42) and 1.10x per operational hour including server startup (1.03 to 1.18), with identical success (72/144 in both arms; S minus Z 0.000, interval -0.028 to +0.028, non-inferior). The gain is well below the roughly 4x decode-speed gain of an unscored engine pilot because these tasks are short and startup, prompt processing and tool calls take much of the time. Reduced rows, phase timings, the frozen plan, the saved analysis, an offline analyzer and original hashes are released; task text, hidden tests, briefs, patches and transcripts stay private. One engine, one model, one drafter; briefs were written once under drafting and reused, so the implementation step only; two label slips in the frozen plan (a stale pool string, the pi version) are disclosed; free RAM briefly approached the guard with no voided attempt. No new model/GPU/API use in preparation. E39 unresolved follow-ups remain open.

## 2026-12-10 - brief writer on a larger pool release

[Selected package](docs/small-evals/brief-writer-larger-pool-2026-12-10/README.md): one run, Qwen4-35B-A3B on Basalt v0.7.0, 72 fresh tasks x 3 repeats (648 attempts, 432 briefs), no review step, following the brief quality and REVISE study. Both briefs lift success over no brief: +0.130 (pi) and +0.102 (opencode); 106/216 (pi), 100/216 (opencode), 78/216 (none). Brief-writing slot, pi versus opencode: +0.028 (95% interval -0.065 to +0.120; label `pi_noninferior`, neither writer shown ahead). The earlier opencode lead (+0.069, marginal) was not reproduced. pi used about 0.20 of opencode's tokens and 0.40 of its wall-clock per brief. Exploratory tier splits all cross zero. Failed attempts were sorted mechanically by file and edit site, not by one reader: 211 of 364 did not touch a file the reference fix changes. Reduced rows, brief-step counts, the frozen plan, the saved analysis, failure categories, an offline analyzer and original hashes are released; task text, task authoring code, hidden tests, brief texts, patches, transcripts and the dev calibration stay private. One model, one machine, one task author; the calibration gate was missed after three pool adjustments and the run went ahead (dev rates N 3/12, P 5/12, O 4/12); two interruptions (an operating-system update restart and a power-off) each cost one step that was rerun once; one wall-clock timeout counts as a failure. No new model/GPU/API use in preparation. E39 unresolved follow-ups remain open.

## 2026-12-09 - brief quality and REVISE study release

[Selected package](docs/small-evals/brief-review-2026-12-09/README.md): one run, Qwen4-35B-A3B on Basalt v0.7.0, 48 fresh tasks x 3 repeats (463 attempts, 144 reviews). A brief matters: +0.257 (pi) and +0.326 (opencode) over no brief. Brief-writing slot, pi versus opencode: -0.069 (95% interval -0.139 to -0.007, marginal, label `pi_worse`; 113/144 versus 123/144), the gap sitting in the 32 easier tasks while both scored 43/48 on the 16 harder ones; pi used about 0.15 of opencode's tokens and 0.37 of its wall-clock per brief. A Qwen4 review step that can send a brief back once (REVISE on 31 of 144) gave +0.028 (-0.007 to +0.069), inconclusive; it flagged 11 of the 31 failed pi briefs and 20 of its 31 flags were on briefs that worked. Failed pi attempts classified by one reader: wrong formula 13, wrong placement 9, dropped condition 6, other 3. Reduced rows, brief-step and review-step counts, the frozen plan, the saved analysis, an offline analyzer and original hashes are released; task text, task authoring code, hidden tests, brief and reviewer texts, patches and transcripts stay private. One model, one machine, one task author; pi was at ceiling on the unscored dev tasks and the 16 harder tasks were not calibrated. Three amendments (A1 to A3) cover tool-timeout and RAM-guard interruptions; two infrastructure-failed rows are published separately. No new model/GPU/API use in preparation. E39 unresolved follow-ups remain open.

## 2026-12-08 - pi harness studies release

[Selected package](docs/small-evals/pi-harness-2026-12-08/README.md): four runs, one repeat each, Qwen4-35B-A3B on Basalt v0.7.0. Brief-writing slot, pi versus opencode: 26/32 versus 23/32 on 32 tasks (+0.094, interval -0.031 to +0.219), then two runs of 16 fresh tasks, 13/16 versus 16/16 (-0.188) and 16/16 versus 15/16 (+0.062); pi used about a fifth to a third of opencode's tokens and 0.37 to 0.50 of its wall-clock in all three. No stable quality difference. Implementer slot, pi versus Patchsmith v5: 26/32 each, the same six tasks failing, pi about 2.6x slower with 2.3x the tokens. Reduced rows, brief-step counts, frozen plans, saved analyses, an offline analyzer and original hashes are released; task text, fresh task authoring code, hidden tests, brief texts, patches and transcripts stay private. One repeat per run, ceiling effects, sampler not observable; a harness choice for speed, not a ranking. Two infrastructure-failed attempts were archived and rerun once (disclosed deviation). No new model/GPU/API use in preparation. E39 unresolved follow-ups remain open.

## E16 exploratory navigation release — 2026-12-08

[Selected package](docs/small-evals/e16-2026-12-08/README.md): 11 local arms and four frontier controls complete; fresh dictionary 27/50 versus grep/glob 29/50 top-five function hits. Exploratory null, no confirmatory freeze, human scorer audit and description validation outstanding. Available reading proxies do not support the proposed saving; exact distinct-output-token metric unavailable. Reports, historical methods digest, selected configuration, aggregates, analyzer, own scorer/synthetic tests and provenance are released. No task text, gold patches, source snapshots, submissions or raw traces; no independent rescoring or inference reproduction. No new model/GPU/API use. E39 unresolved follow-ups remain open.


## E61 article alignment and verified link corrections - 2026-12-08

[Existing E61 evidence](docs/small-evals/e61-2026-12-01/stage-b-results.md): Stage B remains `inconclusive_low_baseline`; success 162/180 versus 172/180 with no regression; 7 versus 1 truncations is post-hoc. Corrected six broken historical relative links: four renamed package targets, one E53 public report destination, and one unavailable E45 draft marked private. No numerical evidence, decisions or analyzer changed. Previous released and original-source hashes retained in provenance; private tasks/tests/transcripts stay withheld. No inference or GPU/API use. E39 unresolved follow-ups remain open.


## E66 selected publication - 2026-12-08

[Released package](docs/small-evals/e66-2026-12-08/README.md). Stopped by user decision at 224/256 original Stage B rows: 96 FreeHand and 128 base-harness Patchsmith rows, zero corrective v5 rows. The launcher omitted PS_HARNESS=v5. The final Inkling block and all corrective v5 reruns were unrun after a 400 s server-restart timeout. Descriptive collection accounting only; no comparative claim. Redacted historical methods, compatibility and freeze records, aggregate counts and original hashes are released; private task material and row-level records remain withheld. No new model run, GPU use, paid API or server action for publication. E39 outstanding follow-ups remain unresolved. Earlier preparation/hold wording in source records is historical; this release supersedes it only for the selected artifacts.

## E67 selected publication - 2026-12-08

[Released package](docs/small-evals/e67-2026-12-08/README.md). Compatibility and development evidence for Qwen4-35B-A3B on Niko1221's Strata engine on one 16 GB card. IQ2_XXS fits; IQ3_XXS is partial. Stage C stopped at 34/36; the fresh low-reasoning 32K gate failed at 35/36. Later user-authorized calculator and self-compaction stages are separate development records, not repairs of those gates. Selected stage summaries, scores, rules and hashes disclose stopped/unrun work; no 1M result or capacity maximum is claimed. This evaluates this engine/quantization/gate setup, not Qwen4 generally. Private prompts, inputs, sealed keys, traces, paths, models and binaries are withheld. No new model run, GPU use, paid API or server action for publication. E39 outstanding follow-ups remain unresolved. Earlier preparation/hold wording in source records is historical; this release supersedes it only for the selected artifacts.

## E68 selected publication - 2026-12-08

[Released package](docs/small-evals/e68-2026-12-08/README.md). One repeat, 32 hidden-test tasks. Bonsai alone/template/Qwen4 brief: 19/15/25 of 32; Qwen4 alone/frozen brief: 14/26 of 32. Model-written brief contrasts clear the frozen lift rule; the template and same-brief implementer contrasts are inconclusive. All 32 reviews said PASS, including seven hidden-test failures; revision never ran. Cross-phase comparisons are descriptive, samplers differ, and intervals are wide. Reduced rows, plans, summaries, offline analysis and original hashes are released; task material, brief text, patches and transcripts stay private. The local baseline decision is Qwen4 on Basalt writing a brief then implementing; this is not a general ranking or equivalence result. Separate from the unrun E68 Buun lead. No new model run, GPU use, paid API or server action for publication. E39 outstanding follow-ups remain unresolved. Earlier preparation/hold wording in source records is historical; this release supersedes it only for the selected artifacts.

## E39 router follow-up, stages 1-4 and closure - December 3, 2026

[E39 follow-up package](docs/small-evals/e39-followup-2026-12-03/README.md): four stages run once each, then closed by user decision (not because the questions were answered). Stage 1: 27/27 correct, no safe RAM floor (healthy requests ran at 0.0 GiB available). Stage 2: 72/72 correct, no natural fault, `natural_recovery_unobserved`. Stage 3: 24 paired tasks, both arms 24/24, local-only 17/24, `route_supported` with a ceiling caveat. Stage 4: 8/8 final, local-only 6 versus 3, descriptive only. Not established: natural fault recovery, a calibrated health gate, live shadow evidence, quota impact. Router default stays frontier-only. Stage 3 and 4 plans, fixtures and per-attempt rows are withheld, so those stages cannot be re-scored here.

## E64 offline memory consolidation â€” December 2, 2026

[Selected package](docs/small-evals/e64-2026-12-02/README.md): mixed local result, no replicated benefit. Consolidated versus online follow-on passes: 9 vs 2, 7 vs 9, 10 vs 11 of 12; differences +7, -2, -1. Round 3 revised the support gate after an edit audit, so it is a revised-design replication. One model, one author, one attempt per cell, ceiling and regex harm-proxy limits; no router/default/product change. Fixtures and runner are withheld, so results cannot be re-run from the public repo. Released tables permit arithmetic checking only; source hashes/redactions are disclosed. Development is explicitly unscored. No new model/GPU/API use; E39 follow-ups unchanged.

## E63 compatibility closeout - 2026-12-02

[E63 package](docs/small-evals/e63-2026-12-02/README.md): closed before any run on 2026-12-01 as `no_supported_16gb_path`; no scores. Documented CUDA setup uses vLLM with 48 GB+ guidance; low-bit results use Apple MLX. Original closure evidence survives only in the draft and tracker row; a new pinned-text recheck records sources, hashes, corrections and limits. Historical draft remains unfrozen/closed. No model, weights or upstream source redistributed; nothing about whether looping helps coding. Upstream may have changed since review. E39 follow-ups remain unresolved.

## E62 coding confirmation - 2026-12-02

[E62 confirmation](docs/small-evals/e62-2026-12-02/confirmation/README.md): closed as inconclusive. 144 attempts; verified tasks/hour A 97.4, B 99.7, C 105.9; accuracy 33, 32, 32 of 48. All three throughput intervals include 1.0; none clears the frozen 1.10 margin. No detectable speed or accuracy difference on these short tasks; no faster/slower coding claim or router/default change. Tasks, analyzer/tests, plan, results, fixture hashes, rows and ledger now published with original hashes and path-redaction provenance. Runner is a method reference with private dependencies; no new model/GPU/API use. Tens-of-seconds tasks do not reach pilot 24K/115K inputs; 24 tasks/two repeats, one machine/model/author. E39 follow-ups unchanged.

Public evidence behind the experiments at [porsync.com/research](https://porsync.com/research).
These are small, hardware-constrained studies, with negative results, uncertain comparisons and unfinished work documented alongside the findings.

## Start here

| Study | Evidence |
| --- | --- |
| Contract extraction replication | [Report and model summaries](portfolio/small-evals/results/e03-replication/README.md) |
| Receipt arithmetic | [Report](docs/small-evals/e07-results.md) Â· [Summary](portfolio/small-evals/results/e07/summary.json) |
| Numeric table summaries | [Report](docs/small-evals/e08-results.md) Â· [Summary](portfolio/small-evals/results/e08/summary.json) |
| Numeric-check replications | [Report and summaries](portfolio/small-evals/results/e0708-replication/README.md) |
| Tool-use replication | [Report and comparisons](portfolio/small-evals/results/e09-replication/README.md) |
| Instruction-following replication | [Results](portfolio/small-evals/results/e13-replication/README.md) |
| Context-summary replication | [Results](portfolio/small-evals/results/e14-replication/README.md) |
| 120B model on 16 GB / coding reliability (E39) | [Interim report](docs/small-evals/e39-results.md) Â· [Local validation](docs/small-evals/e39-local-validation/README.md) |
| Patchsmith/Aider exploratory fixtures | [Report](docs/patchsmith/comparison-2026-11-16/README.md) Â· [159 trials](docs/patchsmith/comparison-2026-11-16/trials.json) |
| Patchsmith v5b vs Aider on four local models (E41) | [Report](docs/patchsmith/harness-comparison-2026-11-19/README.md) Â· [216 trials](docs/patchsmith/harness-comparison-2026-11-19/trials.json) |
| Expert-cache comparison (E40) | [Report](docs/small-evals/e40-results.md) Â· [150 trials](docs/small-evals/e40-data/trials/trials.csv) |

## Check the evidence

Python 3, standard library only; no model calls or GPU required:

```sh
python verify.py
python docs/patchsmith/comparison-2026-11-16/analyze.py
python docs/patchsmith/harness-comparison-2026-11-19/analyze.py
python docs/small-evals/e40-data/scripts/paired.py
python docs/small-evals/e40-data/scripts/timing_sum.py
```

The manifest records hashes and publication transformations. It establishes file identity, not independent certification of the experiments. Public Git history begins with this curated release; private development history is not included.

Read [RELEASE.md](RELEASE.md) before interpreting reproducibility or reusing files. Questions and methodological corrections are welcome as GitHub issues; identify the study, file and claim involved.

**E39 follow-up was run and closed by user decision on 2026-12-03** (see the [follow-up package](docs/small-evals/e39-followup-2026-12-03/README.md)): RAM-health calibration, natural-fault soak, paired held-out routing and a canary. Natural-fault recovery, a calibrated health gate, live shadow evidence and quota impact remain unestablished. The router remains frontier-only; promotion is not established. E40 does not close those gaps.

## CPU-only eval evidence â€” November 17 release

User-authorized release of selected CPU-only follow-ups:

- [E10 fault triggers](docs/small-evals/e10-triggers-2026-11-17.md) and [cached replay](docs/small-evals/e10-cached-replay-2026-11-17.md): six injected faults detected, 12 summaries and 6,315 answer/metric checks match. Independent gold validation and equivalent-mutant classification remain.
- [E21 partial Stage B](docs/small-evals/e21-results.md): 13/108 planned trials recorded, all code-containment checks pass; no dtype comparison. Selected synthetic trials and source hashes included.
- [E36 review preparation](docs/small-evals/e36-review-package-2026-11-17.md): blinded review tooling prepared for 200 frozen items; independent human labels remain pending. Website excerpts and predictions are excluded.

Method scripts require excluded private modules or data; they are not turnkey public reproductions. No model calls or GPU/service actions. Only selected reports, synthetic/aggregate observations and method scripts are released; private traces, source datasets and full private input manifests remain excluded. This authorization does not publish the separate E39 or Sprocket drafts. Historical hold wording in the reports is superseded by their dated authorization notes.


## E39/E41 selected update - November 19, 2026

- [E39 direct CLI baseline B0](docs/small-evals/e39-phase-b0-2026-11-19/README.md): 21/21 independently accepted.
- [E39 B0/B1/original B2 accounting](docs/small-evals/e39-phase-b-2026-11-19/README.md): B1 36/36; original B2 reached no local attempt.
- [E39 separate B2 retry](docs/small-evals/e39-phase-b2-retry-2026-11-19/README.md): 15/15 final passes, 13 local successes and two frontier repairs; one archived quota-interrupted attempt excluded. No speed win or routing promotion; items 1 and 2 remain open.
- [E41 separate n09-n16 blind2 cohort](docs/patchsmith/blind2-2026-11-19/README.md): v5b/v6/Aider passes out of 24: gpt-oss 13/19/23, Qwen3-Coder 14/15/17, Qwen3.6 24/24/23, Edge0 18/17/23. Edge0 v5b is not blind; cohorts are never pooled.

Earlier planned-work/hold wording above is historical; the linked reports give the current measured scope and remaining gaps. This release does not include the separate frontier/Phase A or Sprocket local drafts.

E39 items 1 and 2 remain open: broader plugin-path accounting and actual subscription quota impact, and sufficient host/shadow integration evidence on local-table decisions. Default remains frontier-only; no routing promotion is supported. RAM floor 0 was an authorized accounting deviation, not a recommended threshold or controlled RAM calibration. The cold-start `recent_http400` label came from a synthetic in-memory cooldown initialized at process start, not a real HTTP 400. The retry observed the original five-minute cooldown in the same MCP process.

B0 passed 21/21; B1 passed 36/36 with no local attempts. B1-minus-B0 fixture-balanced mean median overhead was +99,410.5 cache-read tokens, -4,040.9 cache-write tokens, +547.8 output tokens and +13.094 seconds. B2 retry passed 15/15 final independent checks: 13 local successes and two local failures repaired by frontier. One earlier quota-interrupted attempt is archived and excluded, including after its key was rerun. Original B2 smoke/skip and the retry are separate cohorts.

B2-retry-minus-B1 fixture-balanced mean median deltas were -67,376.1 cache-read, -1,186.8 cache-write and -129.3 output tokens, but +306.625 seconds including cooldown and +6.113 seconds after subtracting observed waits. There is no speed win and no promotion conclusion. Fixed CLI context (~25k cache-write and ~92-135k cache-read versus 250-500 task output tokens) can dominate apparent savings. Unweighted token arithmetic is not subscription quota weighting, billed spend or a causal estimate.

E41 blind2 contains 288 saved attempts, separate from n01-n08, tuning, replay and frontier cohorts. Edge0 v5b is not blind; it and the gpt-oss recovery were tuned after earlier failures. The new tasks were held out from that observed tuning, which does not make the intervention blind. Cohorts are never pooled. v6 changes both the completion cap and read-tool policy; unequal budgets and cross-model quant/backend differences prevent a general harness ranking.

Only curated aggregates, outcome/usage rows, configuration, source hashes and offline analysis are released. Private implementation, fixture source, reference solutions (including heldout2_references.json), prompts, patches, transcripts, raw test output and personal paths remain withheld. Counts can be recomputed; generated code cannot be independently rescored from this release. No model runs or API spend were performed for publication.

Run the three E39 package `analyze.py` scripts and the first-set E41 analyzer directly. For blind2:

```sh
python -B docs/patchsmith/blind2-2026-11-19/analyze.py --trials docs/patchsmith/blind2-2026-11-19/trials.json --out recomputed/blind2
python -B verify.py
```

## E39 held-out routing and closeout - November 21, 2026

- [Phase A frontier held-out](docs/small-evals/e39-phase-a-heldout-2026-11-19/README.md): 96/96 frontier trials recorded (aggregate summary).
- [Phase C / C1 held-out route](docs/small-evals/e39-phase-c-2026-11-19/README.md): 48/48 route trials; local baseline for the next item.
- [Phase C1b revision 2](docs/small-evals/e39-phase-c1b-2026-11-20/README.md): 48/48 route trials. blind2 17/24 local-only passes (predicted 15), heldout1 19/24 (predicted 18); 24/24 final passes in each, 12 frontier repairs. n=3 per cell; set 1 informed tuning, so cohorts are not blind and never pooled.
- [Operational closeout pilot](docs/small-evals/e39-closeout-2026-11-20/README.md): 24/24 trials, eight authored synthetic tasks, one repeat per arm. Direct, shadow and route each ended 8/8 on final passes; route had 3 local-only passes, 4 frontier repairs and 1 frontier-only decision. It was stopped once by a subscription usage limit and resumed in a fresh session, which adds startup and order confounding.

No natural OOM or prefill stall occurred, so natural-fault recovery is unverified. Token deltas are relative accounting, not subscription quota; no percentage saving is claimed. C2b was not run, so the runtime classifier is not validated. The router default remains frontier-only and no promotion is supported. E39 items 1 and 2 stay open. Private runners, fixtures, reference solutions, prompts, patches and transcripts are withheld, so generated code cannot be rescored.

## E42 completed engine comparison â€” November 23, 2026

[Report and reproducible saved-label analysis](docs/small-evals/e42-results-2026-11-23/README.md): Invergent's Surogate engine 1.5.15 / stock llama.cpp b11753 correct/h ratio **0.7801 (95% paired item-bootstrap interval 0.7772â€“0.7830)** on the first 4,520 common synthetic tasks, Qwen3.5-9B Q4_K_M, RTX 5060 Ti 16 GB, WSL2, concurrency one. A supplementary reversed-order 30-minute-per-arm repeat returned **0.7805 (0.7754â€“0.7855)** on 1,132 common tasks. Accuracy stayed within the frozen two-point overall margin. H2/H3 refuted, H4/H5 supported, H1 not refuted within sampled resources and private log review. Primary VM continuity remains unverified; memory states differed; intervals cover item sampling with timing fixed, not run-to-run uncertainty. Keep llama.cpp as the default for this configuration; no general engine ranking.

Selected publication authorized November 23. The package releases transformed scoring/timing observations, numerical resource series without absolute timestamps, fixed probe observations, saved summaries, window sidecars, curated configuration, provenance and an offline NumPy analyzer. It recomputes aggregates from saved labels, not answer correctness or inference. Prompts, references, full replies, raw logs/telemetry, operational paths, private implementation, weights, binaries and cache files remain withheld. Sidecar row hashes identify withheld originals; MANIFEST hashes identify released files. No upstream assets or blanket third-party license are supplied. No E39/E43 draft is included by this authorization; E39's outstanding follow-ups remain open.

## E43 incomplete compatibility pilot - November 23, 2026

[Selected compatibility record and offline accounting](docs/small-evals/e43-compatibility-2026-11-23/README.md): smaller bases and separate adapters served 32K, but full Stage A remains incomplete. Original Qwen paging stop, all 16 launched smaller-model attempts and the missing final cell are retained. Runtime repairs passed scripted CPU checks; a new 32-probe development design and conditional two-candidate Stage B scope are recorded. No new model trials, scored study, adapter-benefit claim or routing promotion. Withheld private tasks/code/graders/traces prevent independent rescoring. This selected E43 publication supersedes earlier E43 publication holds only for this package; unrelated drafts remain excluded. E39 follow-ups remain open.

## Selected evaluation articles and evidence â€” November 27, 2026

[Release index](docs/small-evals/publication-2026-11-27/README.md): E47/E49/E50/E51 Inkling pack development sequence; E52/E53/E54/E57 Bonsai eligibility sequence; E55/E56 CPU OCR and matched-DPI rerun; E44 held-out harness comparison. The existing E43 incomplete compatibility package is retained unchanged and linked for its new explanatory article. E29/E31b already have articles. E34 remains user-deferred, E45 excluded, E32 paused, E46/E48 without selected results. E39 outstanding follow-ups remain open.

E54 not_advance becomes E57 advance on a fresh pool; advance means evaluation eligibility, not accuracy superiority or production approval. The E57 accuracy interval -3.33 to +8.89 points includes zero. Two administrative restarts and excluded partial compute are disclosed. E51 did not reproduce the earlier apparent speed advantage. E56 dpi_robust is same-sample evidence, not fresh validation. E43 Stage A remains incomplete and Stage B unrun.

Only selected reports, configurations, summaries, analysis and transformed outcome/timing rows are released. Original-source hashes and transformations are recorded in the package PROVENANCE.json; root MANIFEST.json records released bytes. Absolute machine paths are redacted; unavailable relative links become private-source notes. Private tasks, hidden tests, references, generated code, test output, raw replies/transcripts/logs, operational timestamps, credentials, personal information, weights and private implementation are withheld. Saved labels cannot be independently rescored. E55/E56 publish aggregate summaries and scoring method only; third-party pages, labels and OCR text remain withheld (FUNSD terms unconfirmed). OCRia-nano-1 by LlamaIndex is credited with original model link and license copy, rechecked November 27 for research publication; no weights or model modifications are distributed. No blanket third-party license or endorsement is implied. No new model runs, API spend, server/GPU actions or inference reproduction.

Run the release package's E47/E49/E50/E51/E52/E53/E54/E57/E44 analyze.py scripts with Python 3 and no arguments. E52/E54/E57 output matches the adjacent summary.json. E43's existing analyzer verifies development accounting. OCR aggregate-only release does not support independent full bootstrap/scoring reproduction. This authorization supersedes historical holds only for the selected package and does not release unrelated local drafts.

E44 publication correction: the historical prose total Aider 9/24 was an arithmetic error. Its table and saved green rows agree on **10/24 (41.7%; exact descriptive 95% interval 22.1â€“63.4%)**, with 14 misses. Original text/rows remain intact; the appended report erratum and public analyzer disclose/reproduce the correction. No patch rescoring or model rerun; five fixture wins, zero losses and three ties, p=0.0625, are unchanged.

## E45 v2 local-lane field trial â€” November 24, 2026

[Package](docs/small-evals/e45-v2-2026-11-24/report.md): can a local model (Inkling 2 Mini IQ3_XXS through Patchsmith v5b) take small coding tasks first, with a one-way escalation to a frontier arm, across 60 operator-authored tasks? Verdict rule `auto-verdict-v1`: a task counts as **auto-accepted (test-verified)**, not user-accepted. **Local first pass 26 of 31 (84%; exact 95% interval 66.3% to 94.5%); frontier arm 29 of 29.** Single-file and multi-file tasks passed locally 10 of 10 each (interval 69.2% to 100%); new-script and scorer-summary tasks 6 of 11 (interval 23.4% to 83.3%). All 5 local failures were escalations: 4 stopped on empty assistant turns after only exploring (no file written, context far below the limit) and 1 on a malformed write call followed by a server HTTP 500; the frontier recovered 4 and did not run on the fifth (usage limit). Local time wasted before escalation: 3,772 s. No category meets the promotion conditions (held-out n is 3 to 4 per category) and the router is unchanged. Tests are operator-written and one domain (small stdlib Python scripts), so a high rate can mean weak tests; 11 of 60 tasks were spot-audited. The stall cause (thinking running out, or not) is a hypothesis, not a finding. Rows are reduced; tasks, tests, patches and transcripts are withheld. E39 follow-ups unchanged.

## E61 reasoning-budget stall test, stages A and B â€” December 1, 2026

[Package](docs/small-evals/e61-2026-12-01/stage-b-results.md): does a startup reasoning budget (`--reasoning-budget 2048`) cut the Inkling 2 Mini stall (the whole 8,192-token output spent in reasoning, empty reply) inside the full Patchsmith loop? Local models only, no paid API. **Stage A** (development, 11 tasks from the E45 cohort, 44 attempts): stalls 9 of 22 stock vs 1 of 22 with the budget, per-task paired difference âˆ’0.36 (95% task-bootstrap interval âˆ’0.64 to âˆ’0.14); auto-accepted (test-verified) 14 vs 19 of 22; analyzer decision `promising`, development only. **Stage B** (frozen E57 pool, 90 tasks x 2 arms x 2 repeats = 360 attempts, stock arm re-run fresh because Patchsmith changed after E57): pre-registered decision **`inconclusive_low_baseline`**, because the stock arm stalled only once in the 40 pre-declared primary tasks (the rule needs at least 6). Observed, not part of the decision: success 162/180 stock vs 172/180 budget; truncations 7 vs 1 (6 of the 7 stock truncations in feature_edge_cases, a post-hoc pattern); turns ending at the output cap 54 vs 12; no family regression. The two tasks that hit the 900 s cap on stock stayed slow with the budget. Limits: one model, one budget value, one build; block order C, B, B, C not randomized; the decision rule was written after the old E57 stock failure aggregates were seen (disclosed in amendment 2); acceptance is the sealed hidden suites plus a boundary scan, no diffs read. No confirmation claim, no router or default change. Rows are reduced; tasks, hidden tests, transcripts and the per-turn proxy log are withheld. E39 follow-ups unchanged.

## E59 model-driven context management calibration â€” November 30, 2026

[Package](docs/small-evals/e59-2026-11-30/report.md): does giving Bonsai 2.5 a model-driven context API (collapse and retrieve tools, a usage line, an 85% notice) beat Patchsmith v5's harness elision at a budget where compaction binds? **Not testable.** Only unscored calibration ran (669 attempts, nine runs, 32K and 64K servers, five pools, budgets 2,000 to 48,000); no scored arm was started. No full pool met the pre-declared rule (B below 0.70 and A minus B at least 0.20); one 4-task pilot cell did nominally and its 12-task replication did not. Tight budgets fail by reply truncation, which neither arm addresses; with headroom both arms succeed. A padded system prompt made compaction bind, and the harness elision then hurt: at 48,000, 0 of 12 (all loop stops after the model re-read stubbed files) against 12 of 12 with no management. Arm C made **zero** collapse or retrieve calls in all 36 attempts (`api_not_used`), so its 12 of 12 at 48,000 reflects only the absence of the elision. One model, quantization, runtime and harness; synthetic tasks; calibration budgets were extended after seeing results (disclosed). Rows are reduced; tasks, hidden tests and transcripts are withheld. E39 follow-ups unchanged.

## E58 planner-brief evaluation â€” November 27, 2026

[Package](docs/small-evals/e58-2026-11-27/report.md): does a frontier planner brief lift Bonsai 2.5 through frozen Patchsmith v5? 32 authored tasks, arms A (task text), P1 (claude-sonnet-5-5 brief) and P2 (gpt-6.1-sol brief), two repeats, six blocks, all completed. **No contrast shows a detectable pass-rate effect.** P1 vs A +0.050 (95% interval 0.000 to 0.125, 20 tasks); P2 vs A +0.078 (âˆ’0.016 to 0.188, 32 tasks); P2 vs P1 on the 20-task intersection âˆ’0.075 (âˆ’0.200 to 0.000). P1 ran only the 20 tasks where Sonnet's brief met the 550-word cap (12 rejected, not regenerated), so P1 and A task sets differ. P2's full-set gain disappears on the shared 20 tasks.

A small Hermes delivery check (no performance claim) called the installed `patchsmith` plugin handlers directly: 3 of 5 tasks delivered through route mode plus `apply_patch` and passed the hidden suite, one escalated on a loop, one on low free RAM. Findings: the plugin manifest omits three registered tools; the default router mode never uses the local model; a cold router escalates until it has health history. **Addendum A1:** Hermes v0.23.0 requires a model with at least 64K context, the pinned Bonsai server serves 32K, so the first Hermes attempt failed. **A1 follow-up (2026-11-28):** with Bonsai restarted at 65,536 context for the check only (unfrozen deviation), Hermes chose and called the tool correctly on every attempt; after finding that Hermes does not forward process environment to plugins and fixing a test-command quoting fault, 4 of 5 tasks were delivered through Hermes and passed the hidden suite (meteorite looped). Five attempts kept in `phase2/a1/`; delivery only, no performance claim.

Released: report, configuration, reduced outcome/timing rows in the E57 schema, brief hashes/word counts/timings, stop records, summary, portable `analyze.py` (reproduces `summary.json` byte-identically) and `provenance.json` with original-source hashes and transformations. Withheld: tasks, hidden tests, references, planner brief text, replies, patches, transcripts, logs, weights and private implementation. Saved labels cannot be independently rescored. E39 follow-ups remain open. No paid API, new model run or website change in this release.
