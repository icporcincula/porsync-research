# E79 · Does retrieval still help when the question stops echoing the log?

Protocol, frozen locally 2026-12-15 before the first scored worker call. Follow-up to [E78](../e78-foldback/README.md) (items 1 and 2 of the follow-up list). Code: private generation harness. Exploratory, paired, one sample per question, no judge model, no paid API.

## Why

E78 found that a keyword extract plus the Foldback digest (DL+K) answered 210 of 240 questions against 211 for full history. Two things were left open.

1. **We never ran keywords alone.** We cannot tell whether the digest contributed anything to DL+K, or whether any extra text would have helped.
2. **The questions gave away the answer.** Every explicit E14 question repeats the topic and key words of the sentence that holds its answer. The keyword extract contained all 200 explicit source sentences. Real follow-up questions rarely echo the log so neatly.

## Data and questions

The same 40 synthetic E14 logs (20 steps, about 16K tokens, six planted details each) and the E78 summaries and digests, reused unchanged. Each log gets 21 questions:

- **Five explicit details** (path, number, prohibition, decider, deadline), each asked at four wordings:
  - **L0, original:** the E14 question.
  - **L1, reworded:** the topic name is kept and every other content word is changed ("Where do the settings for the billing export live?").
  - **L2, described:** the topic name is replaced by a description with no shared words ("the routine that ships customer charges over to finance").
  - **L3, no topic:** the question names no topic at all ("Which settings location was mentioned earlier?"). Each log holds exactly one detail of each kind, so the answer stays unique.
- **The implied rule**, asked once with its original question, for continuity with E78.

A script checks that no L2 or L3 question shares a content word (after E78's stopword list) with the answer sentence or its step header, and that L1 shares only topic words. The E14 exact-match answer checks are reused unchanged. Templates and the 20 topic descriptions are in `probes.py`.

## Conditions

Twelve contexts. All compressed contexts use the E14 summary wrapper. Every retrieval snippet is capped at 400 tokens (counted with the 9B tokenizer; E78's briefs averaged 389) and packed with E78's rule: whole sentence units, ranked first, then source order, stopping within five tokens of the cap.

| Arm | Context |
|---|---|
| NC | Full history |
| STL | The 9B's own long summary (~1,485 tokens), from E78 |
| DL | The adapted Foldback digest at the same size, from E78 |
| K | Keyword-overlap extract alone (E78 ranking) |
| BM25 | BM25 extract alone (k1 1.5, b 0.75, no stemming) |
| EMB | Embedding extract alone (nomic-embed-text, cosine, `search_query:`/`search_document:` prefixes) |
| RND | Random sentences alone, seeded per question |
| DL+K | Digest plus keyword extract (E78 reproduction at a fixed cap) |
| DL+RND | Digest plus random sentences: the extra-tokens control |
| DL+B | Digest plus Foldback's brief for that question (600-token cap) |
| STL+K | Summary plus keyword extract |
| STL+EMB | Summary plus embedding extract |

40 logs × 21 questions × 12 arms = 10,080 worker calls. We also record **retrieval hits**: whether the full answer sentence appears in each snippet, scored separately from answers.

## Setup

Worker: Qwen3.5-9B Q4_K_M (SHA-256 `03b74727…`), llama.cpp b11753 (`0c4e85bc…`), port 19214, 40,960 context, one slot, flash attention, Q8_0 K and V, reasoning off, temperature 0, top-k 1, seed 0, 150-token answers. This is the E14 replication and E78 server. Embeddings: nomic-embed-text GGUF (`970aa74c…`) on the same binary, CPU, port 19215. Basalt is stopped for the run and restarted afterwards.

## Frozen questions

Primary contrasts use 40-log paired bootstrap (10,000 draws, NumPy seed 0). They cover explicit questions only, with 5 per log per wording level, unless stated. "L2+L3" pools the 10 described and no-topic questions per log.

- **Q1, does the digest add anything to keywords?** DL+K − K at L0. Supported if the lower bound is > 0.
- **Q2, is it just extra text?** DL+K − DL+RND at L0. Supported if the lower bound is > 0.
- **Q3, does keyword retrieval collapse?** K at L2+L3 minus K at L0. A collapse is defined as an upper bound below −0.20.
- **Q4, do summaries degrade less?** (K L0 − K L2+L3) − (STL L0 − STL L2+L3). Summaries degrade less if the lower bound is > 0.
- **Q5, do embeddings rescue retrieval?** EMB − K at L2+L3. Supported if the lower bound is > 0.
- **Q6, does retrieval still add to a summary?** STL+EMB − STL and STL+K − STL, at L0 and at L2+L3. These are reported with intervals but have no threshold.

All other comparisons are descriptive. There is no multiplicity correction.

## Known limits, stated in advance

- The reworded questions were written by us (by Claude, in the authoring session) with knowledge of the retrievers. They test lexical overlap specifically and are not a sample of real user questions.
- L3 is still a question about a stored fact. It is not a "continue the task" probe. That needs agent transcripts (follow-up 3).
- The retrieval cap is fixed at 400 tokens and Foldback's brief is uncapped below 600, so DL+B may see a different amount of text. Sizes are reported.
- The reused pool, the single worker and single samples are the same as in E78.
