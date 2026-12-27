# Vision reviewers for basketball illustrations

## Second batch with thinking on, 27 December 2026

Keep Qwen4 as the reviewer. No small model matched it. Qwen3.5-9B is the best candidate for fine-tuning, with a caveat about how it words its answers.

| Reviewer and setup | Hits in defects /16 | Hits counting reason /16 | Usable items flagged /13 | Usable items under 90 /13 | AUC | Median seconds | GiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B (current), new | 13 | 13 | 4 | 2 | 0.885 | 4.5 | 14.26 |
| Qwen3.5-9B, new | 2 | 11 | 2 | 2 | 0.820 | 31.6 | 7.1 |
| Qwen3.5-9B, original | 3 | 8 | 4 | 0 | 0.762 | 2.2 | 6.6 |
| Gemma 4 12B, new | 7 | 10 | 5 | 3 | 0.692 | 16.0 | 8.95 |
| Gemma 4 12B, original | 6 | 6 | 1 | 1 | 0.697 | 2.4 | 7.96 |
| Qwen3.5-4B, new | 7 | 10 | 9 | 4 | 0.719 | 27.7 | 4.55 |
| Qwen4-14.8B Edge-VL, new | 8 | 8 | 6 | 7 | 0.786 | 14.2 | 10.43 |
| Qwen4-14.8B Edge-VL, original | 1 | 2 | 1 | 0 | 0.517 | 2.1 | 9.96 |

The first hits column follows the rule fixed before the runs: the labeled defect must be named in the defects list. Several small models instead copied checklist wording from the prompt, such as "readable text or logos", and named the real defect only in the reason field. The second column credits the reason field for every model. It was added after seeing the answers, so treat it as exploratory. Under the fixed rule Qwen3.5-9B scores 2/16 with thinking. Counting reasons it scores 11/16 and flagged two of 13 usable items, against 13/16 and four of 13 for Qwen4. The fixed 8/16 bar for fine-tuning was met only by Qwen4-14.8B Edge-VL, which marked seven of 13 usable items under 90.

Original setup: production prompt and six-frame sheet, thinking off, 1600 tokens. New setup: thinking on, JSON schema, clips sent as six separate 576x1024 frames, 4096 output tokens with a 3056-token thinking budget. The small models used 1024 to 1120 image tokens per image, Qwen4 used Basalt's own sizing and low effort. Several settings changed at once, so the gain cannot be assigned to one of them. Thinking made the small models 3 to 7 times slower than Qwen4, whose Basalt build also uses speculative decoding.

With its experts in system RAM, Qwen4-14.8B Edge-VL used 4.13 GiB of GPU memory on six items and took 16 to 56 seconds each, against 11 to 40 seconds fully on the GPU.

All replies were valid JSON. One pass each, temperature zero, seed 109. llama.cpp b13731 CUDA 12.4 for the small models and Basalt 0.7.0 for Qwen4. The rules were written before the runs, with one amendment to the thinking budget after a three-item Qwen4 check ([protocol](PROTOCOL-batch2.md)). One grader worked from shuffled answers with names hidden, but had seen Qwen4's and some small-model replies while monitoring the runs, and writing style can reveal a model. The same 34 heavily reused items were used, so this is a screen. Memory is the highest dedicated allocation sampled every two seconds or slower. Pinned sources: [unsloth/Qwen3.5-9B-GGUF](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/3885219b6810b007914f3a7950a8d1b469d598a5), [unsloth/gemma-4-12b-it-GGUF](https://huggingface.co/unsloth/gemma-4-12b-it-GGUF/tree/fc034cfff751157913579611efad8462ac1be606), [pocis/Qwen4-14.8B-A3B-Edge-VL-GGUF](https://huggingface.co/pocis/Qwen4-14.8B-A3B-Edge-VL-GGUF/tree/01d38a82c0fc96ac77048c4de83875875e71708a). The 9B weights match unsloth's Q4_K_M by hash.

Run `python score_batch2.py` offline. Rows hold medium, label, score, seconds, hit in defects, hit counting reason, and number of defects listed. Images, prompts and replies are withheld. Next: ask for specific defects in the prompt and test Qwen3.5-9B against Qwen4 on fresh shots before any fine-tuning or routing change. No training or production change.

## Three more reviewers, 26 December 2026

All three used the production prompt and one pass with the settings below. Each input image SHA-256 and prompt matched the saved Qwen3-VL-4B production run. The same 34 items are reused, so this is a screen for candidates. No training or change to production. Rank by the count of labeled problems explicitly flagged in the defects field. A denial, a generic complaint, a different defect or an unparseable response earns no hit. Responses were shuffled within each defective case for manual grading. Style can reveal the model. Good-score counts at 90 are illustrative and do not measure all false alarms.

| Reviewer | Still hits /9 | Sheet hits /7 | Parsed /34 | AUC | Median seconds | Total seconds | GiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B | 2 | 3 | 29 | .726 | 1.935 | 142.08 | 4.04 |
| Qwen3-VL-8B | 2 | 0 | 34 | .562 | 2.395 | 88.58 | 7.05 |
| Gemma 3 4B | 0 | 1 | 34 | .755 | 2.080 | 69.14 | 3.91 |

Qwen3.5 led on identifying the target, far below Qwen4's 12/16. It caught both face violations, multiple balls and an exposed stamp underside. We credited the contested shot because it flagged the failed upward exit and the defender's involvement, though it did not clearly describe possession. Excluding it gives 4/16. Five token-limit failures included two bad, one good and two ambiguous cases. Its batch took almost as long as the historical Qwen4 pass (149.86 s).

The 8B caught the two faces. Gemma caught the double ball. We did not count a generic text-or-logo complaint on a stamp as identifying its emblem. Gemma ranked best among the new models, but gave all ten sheets scores below 90, including all three usable ones. At 90, defective/usable counts passing were 11/12 for Qwen3.5, 13/13 for 8B and 3/9 for Gemma, with invalid answers held for review. Keep Qwen4 and manual inspection. Test any future routing rule on new material.

Memory is the largest Windows dedicated allocation sampled for each server process, excluding shared memory. Samples can miss spikes. Background GPU work overlapped some requests, so timings are indicative. Request totals sum rounded durations across 34 cases, including failures, excluding startup. JSON validity uses the original extraction of an object between the first and last braces after a normal stop, allowing markdown fences. AUC excludes missing scores.

The three Q4_K_M builds ran in llama.cpp 11408 with the same 8192 context and 1600 output limit. Qwen3.5 used reasoning off for direct responses. Projectors were F16 for both 4B models and Q8_0 for 8B. Pinned sources are [unsloth/Qwen3.5-4B-GGUF](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/tree/e87f176479d0855a907a41277aca2f8ee7a09523), [ggml-org/gemma-3-4b-it-GGUF](https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF/tree/d0976223747697cb51e056d85c532013931fe52e), [Qwen/Qwen3-VL-8B-Instruct-GGUF](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF/tree/f982a07559d4a2f6c8744d840bf6fccab30eea96). The original first comparison follows.

## Original 4B comparison

Keep the current reviewer and manual inspection. With the production prompt Qwen3-VL identified the double ball but missed every targeted still defect. Its scores are unsafe for automatic approval.

## Protocol

On 26 December 2026 we replayed 24 stills and ten six-frame contact sheets on a Windows RTX 5060 Ti 16 GB. No full video or audio. The comparison uses the saved first pass of Qwen4-35B-A3B NVFP4 on Basalt 0.7.0 (low effort, 22 December) with the same item keys, labels and production prompt builder. The baseline has no per-request input hashes to independently verify historical bytes. No Qwen4 rerun.

[Qwen3-VL-4B-Instruct GGUF](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF/tree/1cd86afb9a95c410a6038ab3b40d8b578c892266) used Q4_K_M weights and the Q8_0 visual projector with llama.cpp 11408, 8192 context, one slot and GPU offload. All first passes used temperature zero, seed 109, a 1600 token limit, image then intended content and a request for JSON scores, defects, action and reason. An exploratory second prompt on the same 34 images requested observations before assessment after seeing the failures. One accidental CPU launch stopped early and is excluded.

## Reading the results

There were nine defective stills and seven defective sheets. Thirteen other cases were usable and five ambiguous cases count only toward latency and response validity. A hit requires the labeled problem in the defects list. This manual judgment was not fully blind. We counted a bottom-edge rounded object even though Qwen4 was unsure what it was. The reference description itself invites a camera in one case. The nine older sheets had prior Qwen exposure. This small reused set cannot establish accuracy on new productions.

| Reviewer | Hits | Valid JSON | AUC | Median |
|---|---:|---:|---:|---:|
| Qwen4 | 12/16 | 34 | .846 | 3.96 s |
| 4B | 1/16 | 34 | .594 | 1.53 s |
| 4B checklist | 3/16 | 32 | .658 | 3.00 s |

The checklist added both face detections but hit the token limit twice. Its incorrect claim of no release on a shot going to the defender received no credit. A logo observed without flagging it also received no credit. At an illustrative cutoff of 90 the production 4B would pass 14 defective cases and all 13 usable cases. Qwen4 would pass four defective and ten usable cases.

Device-wide sampled highs were 15465, 9684 and 5467 MiB respectively. Another GPU workload overlapped the first 4B pass. Windows dedicated memory samples for the checklist server reached 4.59 GiB, excluding shared memory. Samples can miss peaks. Runtimes, background loads and generation lengths differ.

Run `python score.py` offline. Each results row contains medium, label, score, request seconds and target hit in matched order. Invalid replies count as misses for defective items and have no score. AUC compares each valid good score against each valid bad score with half credit for ties. Timings exclude startup. Private images, prompts and replies are withheld, so grading and inference cannot be independently repeated. Next, test on fresh shots before changing routing. No training or deployment.
