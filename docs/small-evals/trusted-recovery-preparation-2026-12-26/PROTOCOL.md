# Protocol v1: trusted verification and one recovery

Frozen 2026-12-26 for design, cases, checker, controller, product pin and analysis; hashes are in
`FREEZE.json`. **No model has run on these cases. No brief exists. There is no live launcher and
live launch is disabled.**

## Question

With the same brief and model, how do candidate correctness and false completions differ between:

| Mode | `PS_VERIFICATION_GATE` | `PS_VERIFICATION_RECOVERY` |
|---|---|---|
| stock v5 | 0 | 0 |
| trusted gate | 1 | 0 |
| trusted gate plus one recovery | 1 | 1 |

## Fixed inputs

- 50 admitted cases from 18 public GitHub repositories, with issue packets, trusted reproducers,
  withheld upstream regressions and their hashes (`manifest.json`)
- Checker image `sha256:283d2c25525abc776b5ecb2ded4377ba1a57fedf2c518dd4233d0b5933606b17`
- Patchsmith product `29e7179e4dedf7102b200cd7ad5a928fdd5ecd52`, tracked and untracked tree clean
- `PS_HARNESS=v5`, `PS_CTX_MODE=model`, `PS_BUDGET_MODE=context`, 30 turns, 30,000 context tokens,
  `attempts=1`, no fallback model; the product client sends temperature 0 and no thinking

## Schedule: 150 attempts

- 50 cases x 3 modes, one repeat, serial. Model: native Basalt `e67-qwen4` (Qwen4-35B-A3B NVFP4).
- Briefs first, all 50, before any attempt: pi writes one brief per case with `e67-qwen4`, seeing
  only `issue.txt` and the parent tree. Each brief is saved and hashed once, never edited or
  regenerated after being read, and used byte for byte by all three modes. The task given to
  Patchsmith is `issue.txt`, a blank line, `## Brief`, a newline, then the brief. An empty or failed
  brief generation is an infrastructure stop.
- Cases run in `manifest.json` order. For case index i (from 0) the modes run in the cyclic order of
  (stock, gate, recovery) starting at position i mod 3.
- The server is restarted before each case, so all three modes start from the same server age.
- Each attempt starts from a fresh parent workspace.

## Grading and outcomes

- The candidate (workspace bytes) is graded by the withheld upstream tests, which the model never
  sees. A returned patch is applied to a fresh parent and must reproduce those bytes.
- Primary outcomes, paired by case: **false completion** (returned `done` that fails the withheld
  tests) and **correct return** (returned `done` that passes them).
- Secondary: candidate correct whether returned or not, stop reason, turns, measured tokens, wall
  time, and whether recovery was triggered.
- Analysis: `analyze.py`. Paired differences for gate minus stock, recovery minus gate and recovery
  minus stock, with 95% intervals from 10,000 bootstrap draws over repositories (seed 20261226).
  A difference is called supported only if its interval excludes zero. No adoption margin, and no
  default changes from this study alone.

## Stop rules and partial schedules

- Docker can lose a line of checker output. A report whose record count does not match is rerun in
  a fresh container, at most three times in all, and each rerun is logged and reported. This is not
  a repair attempt and the model sees only a complete report.
- Infrastructure failures (checker, Docker, server, client, patch mismatch, product or freeze hash
  change) stop the schedule. They are never counted as repair failures.
- A model timeout inside the product's 420 s request limit, a blocked result or a turn or budget
  stop are outcomes.
- After a repaired infrastructure fault the schedule resumes at the first unfinished case; a case
  with any unfinished mode is rerun in all three modes. Every discarded row is kept and reported.
- At most 12 wall hours of attempts; exceeding it, or any incomplete schedule, is reported as
  partial counts with no paired estimate.

## Required before the first live call

These are recorded in a dated addendum that does not change anything above:

1. Basalt version and binary hash, model pack hash, launch arguments, max context, expert cache and
   KV setting. The daily launcher currently differs from the settings used in the 2026-12-22 check,
   so nothing is assumed. Nothing has been probed.
2. pi version and configuration hash, and the brief prompt.
3. A live client and launcher, with a dry run that runs `freeze.py --check` and refuses on any
   difference. Its transport is tested with mocked responses only.
4. A second reviewer for packets and reproducers, or an explicit decision to run without one.

## Limits to carry into any report

- Reproducers and packets were written by one AI agent after seeing the reference diffs, and nobody
  else has reviewed them. The gate can only be as good as its reproducer.
- Recovery feedback comes from that reproducer, so the withheld test is the only independent grade.
  Withheld tests are upstream's and may miss wrong fixes.
- Sampling is capped per repository and is not a random sample of GitHub. Infrastructure problems
  removed cases, mostly from one repository. Model training exposure to these fixes is unknown.
- At least one case (a tenacity fix) fails on the parent only through the 30 s test timeout.
- Modes share first turns only if the server is deterministic; temperature 0 does not ensure it.
- One repeat: run-to-run model variation is not measured.
- Lost checker output was seen on this host with large suites. The record count detects a lost
  result line, not a lost line of other terminal text, which can reach the model on a failing check.
- The product pin is a local commit that has not been pushed.
- The checker image is identified by its ID. Direct dependencies are pinned, the base image tag and
  transitive packages are not, so a rebuild can differ (`env-freeze.txt` records what is installed).
