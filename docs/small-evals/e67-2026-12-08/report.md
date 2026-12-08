# E67 selected results: compatibility, failed unaided gates and later development

Retrospective selection prepared 2026-12-08 from original local records and frozen run artifacts. Not a new protocol or new experiment. Scores are retained, including failed gates, aborted attempts and unscored development. Earlier “not run” statements describe their stage, not all later work.

## Deployment and development

Machine: RTX 5060 Ti 16 GB, Ryzen 5 7500F, 32 GB RAM. The principal deployment is **Niko1221's Strata engine**, Qwen4 engine 0.1.75.1 CUDA, Control 0.1.75.2, Qwen4-35B-A3B Strata Compact plus Q4 PLE. INT8 KV, one slot, text only, MTP/Loop off in the initial gates. Temperature 0.7, top-p 0.8, top-k 20, min-p 0, presence penalty 1.5 in the Stage C-derived stages. Later changes to effort, tools, placement and KV are explicit below.

The historical llama.cpp development path (master e339c7d31d5c8eeba9d874277289071a4600c6f3, CUDA 13.2, arch 120) is separate. UD-IQ2_XXS fit and ran: 12.3 GB VRAM idle, about 10.9 GB process RAM, 88 tok/s decode and about 2,400 tok/s prefill, all single observations. Retrieval was 3/3 at 7,961 / 15,960 / 26,518 prompt tokens; eight exposed FreeHand tasks scored 6/8. An initial strict-format scorer wrongly recorded 0/3 at 8K; corrected scoring found the answers correct. A 30K rung exceeded the 32,768 window and returned HTTP 400, not an accuracy score. Downloaded file hashes were not recorded at that time.

UD-IQ3_XXS required ten MoE layers on CPU, 14.4 GB VRAM / 13.2 GB RAM and about 52 tok/s. Both tool probes hit the 800-token cap without useful calls. Only 3 of 8 coding tasks had recorded rows, 0/3 accepted, at 712 / 1,200 / 831 s; the 1,200 s row timed out. The background job time limit killed an in-flight attempt with no row. This is partial development, not a quantization ranking or a completed comparison.

The Strata Compact development repeat scored 5/8 exposed tasks, versus historical IQ2 6/8. Harness times were 1,476.2 versus 1,322.9 s; these are descriptive, not a controlled speed comparison. Native two-step tools, reset and retrieval through 26,518 input tokens passed. A direct interval-code response failed syntax validation before five edge cases could run; it was not repaired. Default medium-to-high effort normalization, answer-room reservation and output-cap fitting differ from the historical runtime. No BF16 numerical reference exists. Reduced development rows are secondary selections from an earlier local preparation; task sources and independent rescoring remain unavailable.

## Stage-by-stage record

“Correct” counts integer keys, not independently sampled tasks. Within-seed answers are dependent. Calculator arms receive an extra sentence and schema and share an engine session with matched controls. Later stages use fresh seeds from the same synthetic family, not an independent task-family holdout.

| Stage | Frozen rule / design | Recorded outcome and status |
| --- | --- | --- |
| Original Stage C, 32K INT8, reasoning off | All 36/36; normal stop; local/server count within 8 tokens; reference failure also stops ladder | 34/36: retrieval 18/18, revision 9/9, distributed code 7/9. Three requests completed, no retry/truncation/resource stop. Failed; FP16 and original 64K–1M continuation unrun. |
| Exposed diagnostic, 32 requests | Fixed short/long × INT8/FP16 × off/low matrix, plus operand/arithmetic probes; wrong answers do not stop matrix | Low reasoning 36/36 in every matched cell. Off: INT8 short 33/36, INT8 long 30/36, FP16 short 33/36, FP16 long 32/36. Operand extraction 9/9 throughout; arithmetic-only off 1/3 INT8 and 2/3 FP16, low 3/3 in both. No retries/errors. Descriptive, not a replacement gate. |
| Fresh 32K gate, low reasoning | All 36/36; normal stop; exact token count, zero cached input, positive reasoning; stop on profile failure | 35/36: retrieval 18/18, revision 9/9, code 8/9. Three completed requests; failed; FP16 unrun. |
| Effort ladder, about 26.6K input | Six fresh cases × low/high/xhigh; 4,096 output cap; diagnostic, not a gate | 70/72 low, 71/72 high, 71/72 xhigh; 4/6, 5/6, 5/6 fully correct. Four misses of 216, all code results. All 18 stop; 263 s. |
| Calculator development arm, 32K | Six fresh cases, tool only; 1,024 tokens/turn; descriptive, no matched control | 72/72, 6/6 fully correct; all 18 expressions/copies audited correct in original record. No errors/retries; 121 s. |
| Fresh 32K calculator gate | Tool ≤1 wrong/144; stop, no overflow; every expression must match source operands and output be copied correctly | Tool 0/144 errors, 12/12 fully correct; no-tool 6/144, 8/12 fully correct. Passed changed gate; 0 audit failures; 410.5 s. Exact 95% error upper bounds 2.06% / 8.06%. |
| 64K calculator rung | Tool ≤1 wrong/144; no retries | Tool 0/144, 12/12; no-tool 5/144, 9/12. Passed; max prompt 62,613 tokens; 870 s. Upper bounds 2.06% / 7.16%. |
| 128K calculator rung | Tool ≤1 wrong/144; no retries | Tool 0/144, 12/12; no-tool 4/144, 8/12. Passed; max prompt 126,149; 1,810 s. Upper bounds 2.06% / 6.24%. |
| 256K calculator rung | Intended tool ≤1 wrong/72; frozen order 6 cases × 2 arms | Tool 0/72, 6/6; no-tool 3/72, 3/6. Passed; max prompt 252,142; 2,097 s. Upper bounds 4.08% / 10.42%. Frozen text also says “24 requests” and “144”: stale copied labels, retained/disclosed; 0 errors meets either denominator. |
| Initial 512K, RAM-locked PLE | Four cases × two arms; inherited resource guard | 1/8 started, 0 scored. First request had 510,120 prompt tokens; available RAM <768 MiB for 30 s stopped run about 90 s in. Stored 0/12 empty row, 0 completion tokens, is aborted, not an accuracy miss. |
| Direct-PLE 32K baseline | Changed wrapper reads PLE from SSD; four cases/arm | Tool 48/48, no-tool 47/48. Separate operating point. |
| Direct-PLE 512K | Same changed wrapper; tool ≤1 wrong/48 | Tool 48/48, no-tool 47/48; all stop, 3 calls/tool case; 317–633 s/tool request, 322–326 s/no-tool request. Passed this operating point; about 11 GiB RAM free and guard did not fire. |
| Self-compaction pilot | Two cases, N/C arms; development only | Four stored pilot rows, all excluded from scored results. Original result record says nothing was tuned on scored seeds. |
| Self-compaction scored | Four cases × N/U/C/H; about 160K tokens in 20 chunks; 64,000 prompt cap, 131,072 server window, 40 turns | N 0/48, 4/4 context_budget. U 3/48, three early answers and one context_budget. C 48/48, all four answered; 3 collapse calls each, 20–21 chunks read, peak prompt about 58K. H 0/48, 4/4 max_turns, 45–53 reads in loops. See label defect below. |

At 64K–256K, original audits compare calculator returned values with expected answers, **not an independent expression-text parse**. The 32K gate includes that stronger expression audit. Selected rows omit expression and answer text, so neither audit is independently reproducible here. Original source hashes are retained.

The initial 512K stop is a limit of that placement/resource configuration, not model accuracy. KV growth displaced expert chunks into host RAM while the 10.7 GiB PLE table remained locked. Direct PLE I/O changed that placement; its later success does not erase the stopped attempt.

## Release scope

This selected release covers compatibility, the original failed gates, calculator stages through 512K and self-compaction. Later configuration addenda are outside the authorized publication scope and remain private; omission is not a claim that those stages were unrun. No 1M result or capacity maximum is published here.

## Self-compaction labels and limits

The actual frozen configuration, unlike the earlier draft, uses `instinct_present` when an N/U attempt gets **at least one key** right with a detected note and no collapse call. That weak rule fires once in U; the result record's transcript review says this was partial answering with zeros for unread keys or giving up, not context compaction. Report it as a label/scorer defect, not evidence of instinct. C met `api_used` (4/4 attempts; threshold 2/4) and `compaction_works` (48/48 keys, threshold 80% with API used); C was not below H, so `compaction_hurts` did not fire.

The API brief itself suggests considering compaction at 85% usage. C therefore demonstrates use of a supplied API under an engineered context squeeze, not spontaneous discovery of compaction. The API reimplements an idea discussed by NVIDIA; it is not NVIDIA's code. N/U had no collapse API. H's repeated reads are a harness interaction, not a fair universal claim about context management. The two-case pilot is unscored. E59 used another model/design and is not a matched model comparison.

## Not run, stopped and unresolved

- Original Stage C FP16 and its original 64K–1M continuation: unrun after the 34/36 stop. Later tool/direct/KV stages are new stages, not retroactive passes.
- Fresh low-reasoning 32K gate FP16: unrun after 35/36. Diagnostic FP16 cells did run; they are distinct.
- Initial locked-PLE 512K: only one of eight started, zero scored, seven unstarted.
- Later configuration addenda are outside this selected release; no status or result from those addenda is inferred here.
- Stage D fresh-pool coding comparison, BF16/alternate-weight numerical reference, general coding at long depths and production validation: absent. MTP/Loop ablation and a comparative Bonsai/Inkling context study were not done here. E66 is separate and stopped; this report makes no E66 comparison.

## What this supports, and what would change our mind

It supports compatibility and bounded development findings for a 16 GB GPU/32 GB host. Original unaided accuracy gates failed; adding calculator execution and later changing placement/KV yielded separate successful synthetic operating points. Errors off-reasoning at both short and long lengths, and with FP16 KV, do not isolate context length, weight quantization, architecture or engine. Operand retrieval passed; that does not prove general retrieval reliability.

One machine, one engine/weight combination, synthetic tasks, small samples, one draw per cell, dependent keys and no guaranteed runtime sampling seed limit inference. The four effort-ladder misses and repeated wrong answer suggest arithmetic difficulty, but do not establish a systematic cause or exclude sampling noise. Larger samples, independent task families and an alternate numerical/runtime reference would make stronger attribution possible. Tool-assisted zero-error samples have wide uncertainty; 0/144 permits about 2% error at the reported exact 95% upper bound, 0/72 about 4%. Those answer-level bounds do not establish independent task reliability. No pooled result across stages or context effect is asserted.

Fresh frozen gates with declared failure tolerance, independent expression audits at every depth, more cases/repeats/authors, and separate arithmetic, retrieval and coding outcomes would change this assessment. Compaction needs a corrected instinct rule and a design that distinguishes API guidance from spontaneous context management.

## Evidence boundary

Original plan/results/status hashes are recorded; failed-run operational logs are hashed but withheld. Selected rows preserve numeric saved scores, usage/timing, stop codes and counters, with ordinal IDs. Plans are scalar/rule extracts, not complete frozen inputs. Original records are curated into this report rather than copied: private paths, raw prompts/keys, seeds, task names, expressions and transcripts are omitted. Summary checks are arithmetic on saved labels, not independent rescoring or certification. Earlier local packages included synthetic inputs/keys; this release deliberately excludes them to protect sealed/reusable gates. No new model runs, GPU, paid API or server actions. No publication, commit/push or deployment is claimed by this preparation.

Credits: **Niko1221's Strata engine**, the **Qwen team**, **llama.cpp authors** and **Unsloth** for the historical GGUF path. Third-party weights, binaries and source are not redistributed. E39's unresolved follow-ups and frontier-only default are unchanged.
