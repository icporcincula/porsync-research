# E61: does a reasoning budget cut local-lane stalls in the full loop? Protocol DRAFT (private)

Date: 2026-11-30. **Status: draft for the user's review. Not frozen, nothing run, no GPU used.** Follows [E53](../publication-2026-11-27/e53/report.md) (decision `promising`, replay only), which licensed "a later, separately specified full-loop or fresh-task test". Replaces the open questions in the E45 stall draft (private source; not included in this release) (already superseded by E48/E53). E60 stays deferred; this takes the next free id. It never edits, re-draws or re-scores an e45-v1/v2 row, the sealed cohort (`068b9a2a...`), E48, E52 or E53.

## Question

In the full Patchsmith loop on new-script/scorer tasks, does a server-side reasoning budget lower the local lane's stall rate (blocked/no_tool_calls, empty turns) compared with the stock E45 server, without lowering first-pass acceptance on tasks that already work?

## What E53 does and does not support

- Observed (3 turns, temperature 0): on the two reproduced stalls, per-request budget 1024 and startup `--reasoning-budget 2048` each produced a structurally valid tool call; per-request 2048/4096 converted on only one of two. `req0` emptied reasoning but still ran to the cap.
- Not shown: task success, effect over a whole loop, or any effect at temperature 1 or other turns. v8g-spiral's control did not even reproduce, and startup 2048 stalled on it. The budget is per thinking section, so a loop can re-arm it.

## Design (proposed; to be fixed before freezing)

- **Arms, one variable.** C = stock `stock server script` (no budget). B = `budget server script` (`--reasoning-budget 2048`, the only difference). Same pinned llama.cpp b50/`8d60873`, Inkling 2 Mini UD-IQ3_XXS, `-c 32768`, one slot.
- **Why startup 2048, not request 1024.** The loop client (`llm.py`) sends no `reasoning_budget_tokens`; per-request needs a harness change. The startup flag needs none, so the Patchsmith harness stays frozen. Req1024 (best E53 result, but a client edit) is a later arm if B shows promise.
- **Harness.** Unchanged Patchsmith loop at the E45-v2 settings (temperature 0, think false, 30k context, 8192 per-turn output, 20 min wall cap, same-test-twice escalation). No frontier escalation in the measured path; a local attempt is scored on its own, so the stall rate is not masked by fallback.
- **Tasks.** Two stages, never pooled:
  1. *Stage A, development.* The 11 e45-v2 new-script/scorer tasks (not held-out, since the stall was diagnosed on them), each run in both arms, 3 repeats (seed fixed per repeat, arm order reversed on alternate repeats). Labelled development only; used to check the harness runs and to size the effect.
  2. *Stage B, confirmation (gated on A).* Fresh tasks, authored and verified before any request (oracle passes, no-op fails, rerun deterministic, wrong-answer control), at least 16 new-script/scorer tasks, plus 8 single/multi-file controls to catch regressions. Authoring needs the user's go and builder time.
- **Fixed order.** Server C block, stop, server B block, stop; repeats interleave blocks as in E57 (C r1, B r1, B r2, C r2). One GPU job at a time; refuse if GPU use over 1,500 MiB or free RAM under 4 GiB.

## Measures

Per attempt: status/reason (done, blocked/no_tool_calls, loop_detected, timeout, http error), empty-turn count, turns, tool calls, wall seconds, hidden-test pass (auto-verdict `auto-verdict-v1`, labelled "auto-accepted (test-verified)", never "user accepted"). Added capture: a thin loopback proxy in front of the server that records `finish_reason`, completion tokens and `reasoning_content` per turn, because the loop client discards them. The proxy must not change request bodies; a pass-through test is part of the freeze.

Primary: stall rate = attempts ending blocked/no_tool_calls or with at least 2 empty turns. Secondary: first-pass acceptance, seconds per attempt, tokens per accepted task.

## Prospective reading rule (to be frozen)

- `incomplete`: any planned attempt missing, duplicated or interrupted without a documented amendment. No decision.
- `no_stall_baseline`: arm C stall rate below 15% on the stage's new-script tasks. A reduction cannot be shown.
- `promising`: arm B stall rate at most half of C **and** B first-pass acceptance not below C by more than 10 points on the same tasks, with a task-clustered paired bootstrap (10,000 resamples, fixed seed) whose interval for the stall-rate difference excludes 0.
- `regression`: B acceptance below C by more than 10 points, or any single/multi-file control drops.
- `no_effect`: otherwise.

Stage A can only say `promising` for development; confirmation needs stage B. Thresholds above are proposals, set before data and never tuned afterward.

## Constraints carried over

Subscription `claude -p` only (frontier not used in the measured path); no paid API. No frozen file edited (E45 freeze sets, protected manifest, Patchsmith harness). Never write to `tmp/e45/log.jsonl`, `tmp/e45v2/log.jsonl`, the cohort seal or any `.attempt` marker; E61 has its own log directory (git-ignored). No `--seal-out`. No retries, replacement samples or mid-run retuning; an interrupted attempt is reported, not rerun. Never `git add -A`; no push, no public sync until the user authorizes publication (CLAUDE.md eval-evidence rule then applies: public repo, manifest, article). Spot-audit diffs are for the user to read; I never judge them.

## Cost estimate

Stage A: 11 tasks x 2 arms x 3 repeats = 66 attempts, up to 20 min each; realistic 8-12 GPU hours across blocks. Stage B: 24 tasks x 2 arms x 2 repeats = 96 attempts, 12-20 hours plus authoring.

## Not claimed

No cause beyond raw files, no promotion, no router change, no result about frontier lanes, no pooling with the sealed cohort. Stage A is development evidence on already-seen tasks.

## Decisions needed from the user before freezing

1. Stage A on the 11 seen tasks first (recommended, cheap, labelled development), or go straight to fresh tasks?
2. Arm B = startup 2048 only (recommended, harness unchanged), or also a per-request 1024 arm that needs a client edit?
3. OK to add the recording proxy, given it sits in front of the server but not the harness?
4. Thresholds (stall halved, acceptance within 10 points, C baseline at least 15%): accept or change?
5. Approval of the GPU time for Stage A when frozen. Nothing runs without an explicit go.
