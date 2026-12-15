# E79 · Does retrieval still help when the question stops echoing the log?

15 December 2026 · Exploratory follow-up to [E78](../e78-foldback/README.md) · 40 work logs, 10,080 scored worker calls, no exclusions · [Protocol](protocol.md)

**The best context depended on how the question identified the topic.** On the original and reworded questions, keywords alone, digest plus keywords, summary plus embeddings and full history all tied at 200/200 per wording. When a description replaced the topic name, summary plus embeddings led full history 191 to 158. When no topic was given, full history led 188 to 180. The latter difference is uncertain.

Across the two deliberately zero-overlap wordings, summary plus embeddings answered 371/400 against 346/400 for full history. That pooled advantage is descriptive. It does not establish which method helps an agent resume work. **E79 is closed for synthetic factual recall.**

## Correct answers

Explicit questions only: five per log at each wording, so 200 per column and 400 for L2+L3. Intervals are 40-log paired bootstrap 95% intervals on the rate. Implied is out of 40.

| Context | L0 original | L1 reworded | L2 described | L3 no topic | L2+L3 | L2+L3 rate | Implied |
|---|---:|---:|---:|---:|---:|---:|---:|
| NC · full history | 200 | 200 | 158 | 188 | 346 | 86.5% (82.8–90.0) | 11 |
| STL · own long summary | 174 | 173 | 173 | 169 | 342 | 85.5% (82.0–89.0) | 15 |
| DL · Foldback digest | 124 | 124 | 123 | 123 | 246 | 61.5% (56.2–66.5) | 6 |
| K · keywords alone | 200 | 200 | 1 | 3 | 4 | 1.0% (0.0–2.2) | 7 |
| BM25 alone | 200 | 200 | 1 | 3 | 4 | 1.0% (0.0–2.2) | 3 |
| EMB · embeddings alone | 200 | 200 | 153 | 66 | 219 | 54.8% (51.5–58.2) | 4 |
| RND · random sentences | 13 | 8 | 7 | 8 | 15 | 3.8% (1.8–6.0) | 0 |
| DL+K | 200 | 200 | 122 | 126 | 248 | 62.0% (56.8–67.2) | 8 |
| DL+RND | 128 | 127 | 125 | 127 | 252 | 63.0% (57.5–68.5) | 8 |
| DL+B · digest plus Foldback brief | 192 | 189 | 124 | 123 | 247 | 61.8% (56.2–67.0) | 4 |
| STL+K | 200 | 200 | 172 | 170 | 342 | 85.5% (82.0–89.0) | 18 |
| STL+EMB | 200 | 200 | 191 | 180 | 371 | 92.8% (90.0–95.2) | 17 |

Mean prompt sizes: full history 15,588 tokens; STL and DL about 1,560; each extract alone about 477; summary or digest plus an extract about 1,960; DL+B 1,706. Median call time was 0.15 to 0.30 seconds, and the worker run took 48 minutes.

## Frozen questions

- **Q1, does the digest add anything to keywords? Not supported.** DL+K minus K at L0 was 0.0 (0.0 to 0.0). Both answered every explicit question.
- **Q2, is it just extra text?** Targeted keywords beat random text. DL+K minus DL+RND at L0 was +36.0 points (30.5 to 41.5), meeting the positive contrast threshold. K alone also reached the ceiling.
- **Q3, does keyword retrieval collapse? Yes.** K at L2+L3 minus K at L0 was −99.0 points (−100 to −97.8), far past the −20 threshold.
- **Q4, do summaries degrade less? Yes.** The keyword drop exceeded the summary drop by 97.5 points (95.8 to 99.0). The summary lost 1.5 points from L0 to L2+L3.
- **Q5, do embeddings rescue retrieval? Yes by the frozen threshold, with uneven recovery.** EMB minus K at L2+L3 was +53.8 points (50.3 to 57.3). Embeddings kept 153 of 200 described questions but only 66 of 200 questions with no topic.
- **Q6, does retrieval still add to a summary?** At L0 both extracts added 13.0 points (9.5 to 16.5) to STL. At L2+L3 the embedding extract added 7.3 points (4.5 to 10.0) and the keyword extract added 0.0 (−1.0 to +1.0).

The descriptive pooled difference for STL+EMB minus full history was +6.25 percentage points (95% interval +1.50 to +11.25). Splitting that contrast after the run gives +16.5 points at L2 (+9.5 to +23.5) and ?4.0 at L3 (?8.5 to +0.5). Each interval resamples the same 40 paired logs 10,000 times, NumPy seed 0. DL+B minus DL at L2+L3 was +0.25 points (0 to +0.75). The brief was empty on 340/400 probes (161 L2, 179 L3) and never included the full answer sentence.

## Did the answer reach the context?

Retrieval hits count whether the full planted sentence appears in the extract (400-token cap, 600 for Foldback briefs). They are counted before any worker call and separately from answers, out of 200 per wording.

| Retriever | L0 | L1 | L2 | L3 |
|---|---:|---:|---:|---:|
| Keywords | 200 | 200 | 1 | 3 |
| BM25 | 200 | 200 | 1 | 3 |
| Embeddings | 200 | 200 | 154 | 66 |
| Random | 7 | 7 | 6 | 8 |
| Foldback brief | 160 | 160 | 0 | 0 |

The keyword and BM25 hits at L2 and L3 come from the source-order fill after the ranked sentences run out, not from matching. When the answer sentence reached the context, the 9B almost always used it. Answer counts track hit counts closely for every extract.

## Where the contexts differ by detail

L2 and L3 counts out of 40, in the order path, number, prohibition, decider, deadline.

| Context | L2 described | L3 no topic |
|---|---|---|
| NC | 23, 28, 29, 39, 39 | 39, 40, 37, 32, 40 |
| STL | 39, 39, 35, 20, 40 | 35, 39, 35, 20, 40 |
| EMB | 26, 40, 15, 35, 37 | 0, 40, 0, 16, 10 |
| STL+EMB | 40, 40, 34, 37, 40 | 37, 40, 35, 28, 40 |

- **The summary's weak spot is deciders** (20 of 40 at every wording), as in E78. The summary drops who approved the proposal. The embedding extract fills most of that gap.
- **Full history struggles with described topics,** not with missing topics. With the whole 16K-token log in view, the 9B often failed to map "the routine that ships customer charges over to finance" to the billing export. It then answered with a different step's path, number or forbidden action, or one it made up. With no topic named, it found the single matching detail easily (188 of 200).
- **Embeddings without a topic** found only the retry cap, which has distinctive wording, and partly the decider and deadline. Paths and forbidden actions had no semantic hook.

## What this does and does not show

- At L0, a perfect keyword score leaves no room to measure a digest gain. At L2+L3, adding the digest to keywords raised the count from 4 to 248. Digest alone scored 246 and digest plus random sentences scored 252. Those results are consistent with the digest carrying most of the information on these probes.
- The summary alone answered 342/400 at L2+L3. Keywords added zero net answers. Embeddings added 29. Removing shared content words by design makes this a stress test of lexical matching.
- **Limits.** The rewordings and the 20 topic descriptions were written by Claude in the authoring session, with knowledge of how the retrievers work. They test lexical overlap specifically and are not a sample of real questions. L3 is still a question about a stored fact, not a request to continue a task. The pool, worker, single samples and deterministic answer checks are E78's. Some checks accept substrings despite the protocol?s exact-match shorthand. One standard extract cap (400 tokens, with a separate 600-token brief cap) and one embedding model were tested. There was no multiplicity correction.
- **Next.** E80 combines agent continuation and hinted recall. Repeated compaction and embedding sweeps are deferred.

## Reproduction

Code: private generation harness. `e79.py prepare` builds questions, digests, briefs and extracts and checks that the digests and original-wording briefs match E78. `e79.py freeze` hashed 13 inputs, including this protocol and `analyze.py`, before the first scored call. `e79.py run` is resumable and verifies the hashes. `export.py` writes the text-free `scores.jsonl`, `hits.jsonl` and `summary.json`, and `python analyze.py scores.jsonl hits.jsonl` reproduces the aggregate counts, frozen contrasts and hit table with NumPy. Group scores by kind for the detail table and by arm for token and timing statistics. The split intervals above use the same ci function on the 40 per-log differences in fraction correct. Wall time comes from the private run log.

Setup: Qwen3.5-9B Q4_K_M (`03b74727…`), llama.cpp b11753 (`0c4e85bc…`), 40,960 context, one slot, flash attention, Q8_0 K and V, reasoning off, temperature 0, top-k 1, seed 0, 150-token answers. Embeddings came from nomic-embed-text (`970aa74c…`) on the CPU. One post-freeze change: `export.py`, which is not hashed, now loads `analyze.py` by path because E78's `analyze.py` was first on the import path. No scoring code changed.

## Public scope

Run `python analyze.py scores.jsonl hits.jsonl` here with Python and NumPy. Only arithmetic is reproducible. The private plan, answers, prompts, logs, harness, models and third-party implementation are withheld. [Provenance](PROVENANCE.json) records source hashes. The linked protocol is a public copy with adjusted links. Its original hash is in the freeze.
