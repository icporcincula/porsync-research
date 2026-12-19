# Qwen4 returned code on all six selected problems and passed three

The revised run passed 6, 22 and 84. The total matched the original six attempts. Problem 22 went from an empty final answer to a pass, while 48 went from a pass to a failed submission. All three previously truncated cases reached the thinking limit and returned code after the server intervened. Only 22 passed. All six requests ended normally and took 18.73 minutes in total, including the initial load.

| Attempt on the same six prompts | Code on prior truncations | Passed prior truncations | Passed prior successes | Total passed |
| --- | --- | --- | --- | --- |
| Original | 0/3 | 0/3 | 3/3 | 3/6 |
| Earlier reserve, high effort | 3/3 | 0/3 | 1/3 | 1/6 |
| Short budget, plain int8 | 3/3 | 0/3 | 2/3 | 2/6 |
| Revised v0.9.0 pilot | 3/3 | 1/3 | 2/3 | 3/6 |

All four attempts delivered code on the three prior successes. The short-budget row uses 4,096 thinking tokens and 8,192 total. The other rows use 32,768 total. The earlier high-effort reserve and revised pilot each reserved 8,192 tokens for the answer.

## Recommendation

Keep the answer reserve for future tests and report code delivery separately from correctness. The evidence supports reserving space to finish an answer. It gives no clear reason to expect more passes overall. Keep the original study stopped and its checkpoint separate. Any future accuracy comparison should use a fresh protocol and problems selected independently of these outcomes.

## Method and scope

This December 19, 2026 pilot used six previously inspected LiveCodeBench v6 additions on one RTX 5060 Ti 16 GB. The three earlier truncations (22, 25, 73) and three earlier passes (6, 48, 84) were deliberately selected. We used the [same six prompts](ab6.md) in order 6, 22, 48, 25, 84, 73. One fresh sampled response per prompt, no retries. The original paired study remains stopped at 488/1,050 and ungraded as a whole.

We combined the [answer reserve](replay.md) and the [fixed-cache replay settings](basalt09.md) on Basalt v0.9.0 Windows x64 with the same Qwen4-35B-A3B NVFP4 pack. We used one slot, 40,960 context, int8 KV, direct PLE reads, drafting and the loop guard off, reproducible mode, both swap limits zero and 7,000 expert-cache slots. High reasoning effort, temperature 1, top-p 0.95, top-k 20, min-p 0, neutral penalties and the original first-repetition seeds. We omitted the explicit zero thinking budget and set answer-room to 8,192. The server logged 24,560 thinking tokens within 32,768 output tokens, leaving 16 for transition and 8,192 for the final answer.

A wrap indicates that the server intervened at the thinking limit. Final text and extractable code are separate indicators. Only the isolated LiveCodeBench judge determines a pass. The pinned Docker judge ran offline with a read-only root and a six-second test timeout after passing the existing control. We checked its per-problem verdicts against the ordered metric details. Request times include model loading on the first request and exclude grading.

The [original and reserve-only results](diag15.md) and [shorter budget](ab6.md) came from earlier runs. Multiple settings and the engine version changed. Reused seeds do not make these identical draws. This selected sample cannot estimate overall accuracy, isolate a causal effect, or establish long-answer reproducibility.

Run [pilot09.py](pilot09.py) beside [the reduced rows](pilot09.csv), [diag15.csv](diag15.csv) and [ab6.csv](ab6.csv) to recount. [Hashes](pilot09.json) identify the inputs and outputs. Independent grading and log verification require withheld artifacts. Prompts, IDs, candidate code, private scripts, raw responses, logs and weights are excluded.
