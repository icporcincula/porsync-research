# Fresh matched benchmark: stock v5 vs fixed generated verification (frozen 2026-12-18)

OWNER material. Never expose this package root, `owner/`, `generate.py`, `validation.json` or
reference fixes to an agent. No scored attempt has run at freeze time.

## What is compared

Twelve new deterministic string-transform tasks (bytesize, camel, dedent, hexcolor, mask, normpath,
ordinal, rle, semver, sentence, squeeze, title), authored for this run. None reuses a task, spec,
fixture or expectation from the 2026-12-18 pilot (slug, dedupe, suffix, newline, percent, csv,
tabs, prefix, decimal, html) or the roman-numeral tasks found in earlier pools. Hidden expectations
are literal and written from the issue text, not computed from the reference. Specs are stated
precisely to avoid the pilot's slug-style ambiguity. Docker validation (`validation.json`): every
baseline passes its visible test and fails at least one hidden assertion; every reference passes
all (51 hidden assertions in total, 4–6 per task).

- Arm **stock**: Patchsmith product `993e7bb65d4c5ad64419104adbb3a4a6461dac9d`, `PS_HARNESS=v5`,
  gate off (`PS_VERIFICATION_GATE`, `PS_CASE_RUNNER`, `PS_CASE_CONTRACT` unset).
- Arm **generated**: same commit, `PS_HARNESS=v5`, `PS_VERIFICATION_GATE=1`,
  `PS_CASE_ATTEMPTS=2`, `PS_CASE_RUNNER` = v2 Docker launcher running `owner/runner.py`,
  `PS_CASE_CONTRACT` = ISSUE.md + "Raw UTF-8 stdin; transform(input) exact UTF-8 stdout, no added
  newline." `PS_ISSUE_REPRODUCER` unset.
- Both: Basalt v0.7.0 `e67-qwen4` (Qwen4-35B-A3B NVFP4) at `http://127.0.0.1:8096/v1` only, no
  fallback; 30 turns; 30000 context budget; one outer attempt; 900 s wall deadline including gate,
  regeneration and correction; 120 s request timeout; 20 s checks; only `app.py` editable;
  `PS_TEST_COMMAND` = v2 Docker visible check. Same shared pi brief and same task commit per pair.

## Order and execution

`slots.json`: 24 slots, alphabetical tasks, stock-first for tasks 1, 3, 5, ... and generated-first
for 2, 4, 6, ... (6 each). Sequential, no concurrent GPU work, no reruns of any slot, no manual
intervention. Driver: `tmp/ps-pilot-execution-v2/run_matched_v2.py --live --output <new dir>`.
Transport: killable subprocess per request bounded by min(120 s, remaining deadline); one retry only
for a refused connection before any response; every request logged with usage. Stop on model or
service mismatch.

## Grading (independent, isolated)

Saved pre-rollback `app.py` (or final file) is scored by `grade_worker.score` (v2) in a separate
Docker worker per assertion: no network, read-only root, nonroot, dropped capabilities, 128 MiB,
1 CPU, 32 PIDs, 20 s, byte-exact UTF-8 I/O. Owner expectations never enter the container; scores
never reach an agent. Unchanged baseline or missing candidate fails. Every visible and hidden
assertion must pass.

## Outcomes and analysis (pre-specified)

Per slot: candidate pass (independent), returned repair = candidate pass AND status done AND
non-empty diff, false completion = status done AND candidate fails, status/reason, corrections,
case regenerations, wall/request seconds, requests, prompt/completion/cached tokens, retries.
Paired: both/stock-only/generated-only/neither for candidate pass and returned repair; exact
two-sided McNemar p reported descriptively. n=12, one sample per arm: exploratory; no superiority,
equivalence or real-repository claim.

Case adjudication (generated arm, owner-side, after all slots): each accepted case and each
rejected case is run through the trusted reference in the same Docker worker. A case is valid when
the reference output equals `expected` exactly; classify blocks as invalid case, valid case with a
defective candidate, or harness/infrastructure. Blocked, error, timeout, refusal, invalid-case and
already-green outcomes stay in every denominator and are reported separately.

Local monetary cost is unpriced (no measured energy or rate). Shared pi brief preparation is
separate. Its durations are in `briefs/*.meta.json`. Token usage is unavailable in pi text mode.

## Documented changes from the pilot protocol

1. Product `993e7bb`: data-only case prompt, surrogate rejection, opt-in regeneration
   (`PS_CASE_ATTEMPTS=2` here), stdout-only case comparison, explicit invalid-UTF-8 handling.
2. Harness v2 (`tmp/ps-pilot-execution-v2`): byte-exact stdin/stdout launcher and worker; feeder
   always closes stdin; unencodable input fails before a container starts. The original harness
   is preserved unchanged.
3. New task set (12 tasks, 24 slots) and bytes-exact owner runner.
4. pi briefs: same command, prompt and model, run from an empty temporary directory rather than the
   package root. Acceptance rule, adopted before freezing because one brief came back degenerate:
   a brief must be at least 800 bytes and contain no attempted tool call. A failing brief is
   regenerated with the identical command, at most twice more, and every attempt is kept. squeeze
   failed attempt 1 (182 bytes, a tool-call attempt; kept in `briefs/rejected/`) and was accepted
   on attempt 2. The other 11 were accepted on attempt 1.

## Commands

    python -B verify.py                    # SHA256SUMS.json covers every file but itself
    python -B generate.py --validate       # Docker validation (never regenerate a frozen copy)
    python -B tmp/ps-pilot-execution-v2/run_matched_v2.py --live --output C:/tmp/ps-bench-live-NEW

`briefs.py` makes model calls and must not be rerun after freeze.
