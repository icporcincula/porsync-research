# Qwen4 answer reserve diagnostic, December 18, 2026

December 19 update. See the [later checkpoint and diagnostic](ab6.md). The counts below describe December 18.

Reserving 8,192 tokens for the final answer recovered code on every retry. Only one of the 20 retries on previously truncated problems passed the tests.

The [original paired evaluation](basalt-reasoning.md) remains paused after 175 Gemma and 98 Qwen generations in repetition one. On the same first 98 problems, Qwen exhausted the cap 28 times and Gemma twice. The remaining 777 generations are outstanding. There is no full comparison score. Keep this diagnostic separate from the original runs.

## Results

| Qwen4 configuration | Code on 10 prior truncations | Passed on those 10 | Passed on 5 controls | Total passed | Request minutes |
|---|---:|---:|---:|---:|---:|
| Saved high, no reserve | 0 | 0 | 4 | 4/15 | 34.58 |
| High, reserve | 10 | 0 | 2 | 2/15 | 26.79 |
| Low, reserve | 10 | 1 | 2 | 3/15 | 29.58 |

Every control returned code. Both retries passed controls 6 and 59 and missed 48 and 84, which originally passed. Only low solved previously capped row 94. Basalt intervened on all ten capped cases at high effort and nine at low. It also intervened on low control 48. Neither setting warrants selection on these data. Check any revised protocol on fresh, representative problems before committing to a full run.

## Design and limits

We selected from Qwen's first 98 AtCoder problems after observing truncation. Within each difficulty and outcome, we took the lowest SHA-256 digests of the UTF-8 string "diag15-v1:N" with N the one-based test6 row number in decimal. Cases comprised eight hard and two medium capped rows with no extracted code. Controls comprised three hard, one medium and one easy row that returned code, selected before judging. The same hash ordered the 15 problems, alternating high-first and low-first starting with high. Each received one fresh sample per setting. The earlier baseline was reused. This deliberately enriched sample cannot estimate overall accuracy or isolate the effect of the reserve from sampling variation.

We used the original Qwen4 35B A3B NVFP4 pack, RTX 5060 Ti 16 GB, Basalt 0.7.0, prompts, sampling and repetition-one seeds from the linked protocol. Seeds do not replay outputs under speculative sampling. Both new settings omitted the explicit zero reasoning budget and set answer-room to 8192. The server confirmed 24,560 thinking tokens plus 16 wrap-up tokens within the 32,768 total. The loop guard stayed off. All 30 new replies stopped normally. Code presence means a nonempty extraction from the final answer. The isolated LiveCodeBench judge passed its control and graded all 45 answers, including empty submissions. Request times include initial model loading on high row 84 and exclude scoring. They are descriptive only.

Run python diag15.py offline beside [the reduced rows](diag15.csv). The wrap column records a server-forced end to thinking. [Provenance](diag15.json) lists hashes of private inputs and outputs. Text, IDs, reasoning, code, weights, local scripts and logs are withheld. Public rows reproduce the counts and times. Independent regrading and log checks require private artifacts.
