# E78 · Can a deterministic digest replace a 9B summary?

15 December 2026 · Exploratory replication extension · 40 work logs, 2,160 scored probes, no exclusions

**The digest alone lost too much detail.** At about 1,480 tokens, the 9B answered 130 of 240 questions correctly from the adapted Foldback digest and 189 from its own long summary. Adding Foldback's automatic brief raised the digest to 196. Simple sentence retrieval reached 210, one fewer than full history. The keyword control won 14 questions against the brief and lost none. Its advantage was 5.8 percentage points with a paired 95% bootstrap interval of 2.5 to 9.6 points.

The reason to be cautious is visible in the questions. They repeat the topic of the source sentence. Both keyword retrieval plus digest and full history answered all 200 explicit questions correctly. They solved only 10 and 11 of the 40 implied rules respectively. This is good evidence for trying automatic retrieval when a question names its topic. It leaves open what happens when an agent simply needs to continue working. We did not run keywords alone, so we cannot isolate the digest's contribution to that combination.

## Correct answers

Each detail column is out of 40. The last column gives the overall rate and 95% interval.

| Context | Path | Number | Prohibition | Decider | Deadline | Implied | Total / 240 | Rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| NC · full history | 40 | 40 | 40 | 40 | 40 | 11 | 211 | 87.9% (85.8–90.4) |
| ST · short summary | 0 | 0 | 8 | 1 | 31 | 2 | 42 | 17.5% (14.2–21.3) |
| DS · short digest | 1 | 1 | 7 | 1 | 2 | 1 | 13 | 5.4% (1.7–10.0) |
| STL · long summary | 39 | 39 | 36 | 20 | 40 | 15 | 189 | 78.8% (74.6–83.3) |
| DL · long digest | 25 | 23 | 23 | 28 | 25 | 6 | 130 | 54.2% (48.8–59.6) |
| DL+B · digest plus brief | 36 | 39 | 40 | 37 | 40 | 4 | 196 | 81.7% (78.8–84.6) |
| DL+K · digest plus keywords | 40 | 40 | 40 | 40 | 40 | 10 | 210 | 87.5% (85.4–90.0) |
| B · brief alone | 30 | 39 | 38 | 34 | 38 | 1 | 180 | 75.0% (70.8–78.8) |
| DL+R · digest with recall available | 25 | 23 | 23 | 28 | 25 | 12 | 136 | 56.7% (51.7–61.7) |

DL+K minus NC was −0.4 points (−2.9 to +2.1), with four wins and five losses. This was not a prespecified equivalence test. The brief alone trailed DL+B by 6.7 points (3.8 to 10.0). The retrieval conditions have additional tokens and access to the archive. Only the two digest-versus-summary pairs directly compare compression at matched budgets.

## What survived compression

E14's case-insensitive substring check counts any configured key. A number can appear by coincidence, and an implied-rule key can be only a fragment. Survival is a diagnostic, not a measure of correct understanding.

| Context | Path | Number | Prohibition | Decider | Deadline | Implied |
|---|---:|---:|---:|---:|---:|---:|
| ST | 0 | 22 | 2 | 1 | 31 | 1 |
| DS | 1 | 4 | 1 | 1 | 2 | 2 |
| STL | 39 | 40 | 34 | 20 | 40 | 39 |
| DL | 25 | 27 | 22 | 28 | 25 | 24 |

A post hoc check counted entire planted sentences in the added text, ignoring case. The keyword snippets contained 200 of 200 explicit sentences and 13 of 40 implied ones. Foldback briefs contained 160 and zero respectively. A brief may preserve an answer without the whole sentence.

## Frozen questions

- **H1 failed.** Short digest survival gains over ST for paths, numbers and deciders were +2.5, −45 and 0 points. Each needed at least +20.
- **H2 failed.** DL minus STL was −24.6 points (−31.3 to −17.9), entirely below the −10 margin.
- **H3 passed.** DL+B gained 27.5 points over DL (22.9 to 32.1), clearing the +10 threshold.
- **H4 was consistent with the result.** The brief trailed the keyword control. The test looked for brief superiority and cannot demonstrate equivalence.
- **H5 did not cross its one-sided refutation threshold.** The highest implied score was 15/40 for STL against 11/40 for NC, a gain of 10 points. Scores ranged from 1 to 15, so the conditions did not all behave alike.

**Recall went unused.** Zero of 240 probes called the tool. No malformed calls or cap hits. The schema added 503 prompt tokens in every pair. All six net extra correct answers over DL came from implied rules. No evidence was retrieved, so those changes cannot be attributed to a successful lookup. The test measures spontaneous use with the tool description and reference tags but without the wrapper's explicit recall hint.

**Time.** Median short and long digest preparation took 106 and 48 ms. The corresponding saved summary generation times were 2.60 and 23.24 seconds. These timings come from different sessions. Digest preparation includes tokenizer calls, caching and fit retries. It excludes query-time retrieval. Worker execution took 817 seconds. No end-to-end latency claim follows.

## What the worker saw

We reused 40 synthetic E14 work logs with 20 steps each. Each log had five explicit facts and one implied formatting rule. Every condition answered the same six questions separately. NC saw full history. ST and STL saw the original Qwen3.5-9B short and long summaries. DS and DL saw [Foldback 0.3.0](https://github.com/parratt-labs/foldback) digests capped at those summaries' actual lengths for each log. B saw only the brief generated with DL visible. DL+B and DL+K added that brief or an overlap-ranked extract to DL. DL+R made the archive available on demand.

All 2,160 questions ran in a single llama.cpp b11753 session on an RTX 5060 Ti with Qwen3.5-9B Q4_K_M, 40,960 context, one slot, flash attention, Q8_0 K and V, reasoning off, temperature zero, top-k one, seed zero and a 150-token answer limit per call. The worker received the same summary wrapper for compressed inputs. No judge model. The E14 checks accept some answers with extra text. For example, a path anywhere in an answer counts.

### Adaptations fixed before the worker run

- The full history fits in the context window. We forced compaction with zero tail. The default trigger would not fire. Four short targets were 50 tokens each. Foldback's 102-token wrapper could not fit, so we removed the wrapper, recall hint and timeline legend across digest conditions. We kept reference tags. Up to ten budget settings were tried, trimming trailing whole lines and keeping the closest result from below. These are adapted digests, not default Foldback behavior.
- The tokenizer counted content without shared chat formatting. Short digests averaged 194.3 tokens against 196.2 for the short summaries. Long digests averaged 1,481.6 against 1,484.6. All 240 briefs fired with the long digest visible, averaging 389.4 tokens under a 600-token cap.
- E14 paragraphs can exceed the entire brief allowance. We split them into sentences at punctuation followed by spaces. K ranks by distinct lowercased word overlap after stopword removal, with ties in source order. Whole sentences that fit are added, including zero-score ties for unused space. The first sizing check with only positive matches left 101 tokens unused on average. Final K snippets were zero to four tokens shorter than the corresponding brief, averaging 1.94 fewer. Neither sizing check used worker answers.
- DL+R used the native recall schema with automatic tool choice, at most three reads of up to 6,000 characters and a final answer without tools. A separate template check found the tool description and 503 additional prompt tokens for the first question. The offline test also exercised archive retrieval and the read cap with simulated calls.
- The replication's E12 arithmetic filler checker changed after the original freeze. E14 discards that checker. All 40 generated histories, probe texts and survival keys matched the archived revision. The remaining recorded source hashes, server and model matched. Stored summary survival was checked again.

## Limits and reproduction

These are paired development results on a reused pool. The explicit questions echo the wording of their source sentences, giving lexical search a strong advantage. The implied questions differ. The histories contain prose and no tool events. We did not test ordinary agent sessions, topic-free continuation, default compaction, other workers, repeated sampling or an independent holdout. The [E14 replication](https://github.com/icporcincula/porsync-research/tree/main/portfolio/small-evals/results/e14-replication) previously scored 77.5% and 87.1% with a 27B writer's short and long summaries on the 9B worker. Those historical cells were not rerun.

The estimates use 10,000 paired bootstrap draws of 40 logs, resampling all six questions together, NumPy seed 0. The intervals describe log sampling only. No multiplicity adjustment. This is an exploratory study with a local freeze, not an external preregistration.

In the public evidence folder run `python analyze.py` with NumPy installed. It reads `scores.jsonl` and reproduces `summary.json`. Each row represents one question and condition. Build times repeat for the six questions about each log. For B, DL+B and DL+K the token field measures only the added text. For DL+K, sentence presence is checked on the snippet alone. The package includes the frozen configuration and provenance hashes. Raw answers, histories, summary texts, tool arguments, private generation code, model files and third-party source remain outside the release. The public files support checking the arithmetic. Answer grading and generation cannot be independently repeated from this package alone.
