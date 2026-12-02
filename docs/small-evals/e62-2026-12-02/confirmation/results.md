# E62 confirmation results (2026-12-02): inconclusive, closed

Published confirmation record; local status line superseded. Frozen plan: `confirmation-plan.json` (redacted public copy; original commit `13c7a358`, SHA-256 `763d807b1bd33157624e6bb03841884c70a3ea0bed2a4259c4f2bbe3e6d93f80`). Run authorised by the user on 2026-12-02; no stop rule fired.

## What ran
144 scored attempts: 3 arms x 24 fresh tasks x 2 repeats, one server load per block (A1, B1, C1, C2, B2, A2), unscored warmup per block, temperature 0, seed 6262, thinking off, 32768 context, 1,200 s cap per attempt. Whole run about 63 minutes. Qwen3.6-35B-A3B Q4_K_M on the RTX 5060 Ti 16 GB. Arm A llama.cpp v1.1.0 (q8_0 K and V, log-confirmed at -lv 4); B HyperStrata `43d98a2f` q8_0; C same commit q4_0 (`--lookup 0 --window 1`).

## Outcome
All attempts completed. Failures were all `wrong_patch` (no timeouts, server errors, out-of-memory or boundary violations in the scored rows). Available RAM after each load stayed above 9 GiB.

| Arm | Verified | Seconds | Verified tasks per hour |
|---|---|---|---|
| A | 33/48 | 1219.7 | 97.4 |
| B | 32/48 | 1155.1 | 99.7 |
| C | 32/48 | 1088.0 | 105.9 |

Paired task-cluster bootstrap, 10,000 resamples, seed 6262, 95% percentile intervals:

| Contrast | Throughput ratio | Accuracy difference | Decision |
|---|---|---|---|
| B vs A | 1.02 (0.84 to 1.21) | -0.021 (-0.083 to +0.042) | inconclusive |
| C vs A | 1.09 (0.88 to 1.36) | -0.021 (-0.146 to +0.104) | inconclusive |
| C vs B | 1.06 (0.93 to 1.23) | 0.000 (-0.104 to +0.104) | inconclusive |

## Reading
- No arm cleared the frozen `promising` rule (ratio lower bound above 1.10 with accuracy lower bound at least -0.05), and none triggered `slower` or `accuracy_loss`.
- Attempts were short (tens of seconds), so these tasks mostly exercise short context where the pilot already showed little difference between arms; the pilot's elapsed-time gaps appeared at 24K and 115K input, which these tasks do not reach.
- Accuracy intervals are wide (24 tasks, two repeats). One machine, one model, one author.
- Not licensed: any claim that HyperStrata is faster or slower for coding, any router or default change.
- The analyzer prints `rule_status: proposed_unfrozen`; the frozen plan file is authoritative.

## Closeout
E62 is closed 2026-12-02 as `inconclusive` on the confirmation. Raw rows, ledger and analysis are in `[local-run-directory]` (`rows.jsonl`, `ledger.jsonl`, `analysis.json`), outside the repo. A longer-context coding follow-up would need a new protocol and the user's approval.
