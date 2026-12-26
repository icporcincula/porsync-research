# Can a 4B vision model review basketball illustrations?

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
