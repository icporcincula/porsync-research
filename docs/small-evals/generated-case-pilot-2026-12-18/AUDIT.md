# Pilot audit — 18 December 2026

Retrospective adjudication of the generated-arm slots blocked as `unverified` although their saved candidates passed independent scoring (csv, dedupe, newline, tabs), and of the three generated execution errors (decimal, percent, slug). Original rows, scores and the 164 raw-file hashes in `provenance.json` are unchanged; nothing was rerun or rescored. All code (baseline fixtures, trusted references, saved candidates) ran only in the pilot's restricted Docker worker. The product path was reproduced through the pilot's own Docker launcher, which also runs code only inside that worker.

## Causes found

| Cause | Where | Effect |
|---|---|---|
| H1: the launcher used Windows text-mode stdio, so output `\n` became `\r\n` and input `\r` / `\r\n` collapsed | evaluation harness | any expected value containing a newline could never match, on baseline or on a correct repair |
| H2: the launcher decoded stdin with the ANSI code page under the product's minimal environment, turning valid UTF-8 into a lone surrogate; the feed thread then failed without closing stdin | evaluation harness | slug's runner waited out the 20 s timeout and was reported as an infrastructure error. The model's case contained no surrogate |
| P1: the case prompt did not say that `input` is literal data | product | 3 of 10 cases were source code (csv, dedupe, decimal) |
| P2: one generation with no feedback | product | an over-length case (decimal) or an already-green case (percent) ended the attempt with no chance to restate it |
| P3 (latent): case output was compared with stderr merged into stdout | product | not triggered in this pilot |

## Per task

| Task | Adjudication |
|---|---|
| csv | bad expectation: source code as input and expected; the trusted reference fails the case. The block was a correct fail-closed outcome on an invalid case |
| dedupe | source-code case plus H1, plus a real candidate defect: both arms' candidates violate the issue's "exact tokens" rule on whitespace and empty tokens, which owner hidden tests do not cover |
| newline | valid case and expectation; blocked by H1. The generated candidate also has an uncovered real defect on a trailing lone carriage return; stock does not |
| tabs | valid case and expectation; blocked by H1. The candidate is correct |
| decimal | invalid format: a pytest file over the 4096-character bound |
| percent | valid but uninformative: the buggy baseline already produced the expected output |
| slug | ambiguity plus H2: the expectation requires Unicode composition that the issue neither requires nor forbids, so the trusted reference fails it. The infrastructure error was H2 |

Post-hoc spec probes (three per task, written after seeing outcomes, valid only where the reference passes them; exploratory, no score change): dedupe 1/3 in both arms, newline generated 2/3, all others 3/3.

## Consequence

The published pilot numbers stand as recorded, but the generated arm's returned-repair count is not a clean measurement of the gate. Two blocks (newline, tabs) were harness defects against valid cases, and harness defects H1/H2 affected only the generated arm. Fixes: product [993e7bb](https://github.com/icporcincula/patchsmith/commit/993e7bb65d4c5ad64419104adbb3a4a6461dac9d) on the draft PR branch (P1–P3, opt-in bounded regeneration), plus a separately versioned byte-exact harness, with the original preserved. A fresh matched benchmark on new tasks followed: [generated-case-matched-2026-12-18](../generated-case-matched-2026-12-18/README.md). Literal cases, code, transcripts and audit scripts stay private.
