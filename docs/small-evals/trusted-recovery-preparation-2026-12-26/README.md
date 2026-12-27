# Trusted verification and one recovery: preparation status

**Update, December 27, 2026:** these 50 cases have now been run with Qwen4 under changed settings, listed in that report. See [results](../patchsmith-gate-followups-2026-12-27/README.md). The text below describes the state before that run.

2026-12-26. **Preparation only. No model has run and there are no results about model or harness quality.** There is no live launcher and no brief exists.

The planned study compares Patchsmith v5 as it is, with a trusted reproducer gate, and with the gate plus one recovery attempt: 50 real fixes from 18 public repositories, three modes, 150 attempts. The design is in [PROTOCOL.md](PROTOCOL.md).

## What was checked offline

These checks used scripted replies in place of a model, so they test the harness only.

- All 50 cases passed six admission gates, each run twice, and a full gate rerun gave the same verdicts.
- One uninterrupted run of 300 checks (50 cases, three modes, two scripts) behaved as expected. It matched the 216 rows of an earlier stopped run on status, candidate bytes, patch bytes and withheld-test grade. No rows were merged.
- Injected checker failures, a tampered reproducer and a forged candidate stopped or were detected; a rejected candidate was rolled back.

## Faults found and fixed

- A returned patch did not reproduce the candidate bytes on Windows because an upstream `.gitattributes` converted line endings. The check still requires identical bytes.
- Docker sometimes delivered one line less checker output than pytest wrote, without changing the exit code. The checker now counts records and reruns an incomplete report, at most three times. The final run logged 7 such reruns.

## What is not public

Case identities, issue packets, reproducers, withheld tests, controller code and raw logs stay private so that the cases remain unexposed before the live run. The result above therefore cannot be reproduced from this repository.

Identifiers of the private freeze (SHA-256): freeze record `96108c4d4097d08ab919567e9f7c2bc2d1351acfe41f1ec7afbbe4e92064a66f`, case manifest `27b860e1081d5734e3178ae0a1ca062fcd03ab91ef7824ef7c384c6f86a30300`, protocol `d1bd07e011b9c771c41622f3598109df81ea246f3f0d2aeda23a995ba97c5d5a`.
