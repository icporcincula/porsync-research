# B3 whole-repository repair comparison: protocol

Frozen with the 20 case records before any scored attempt (see `frozen/MANIFEST.json` for hashes). Exploratory, single run, no statistical superiority claim. Follows the [15 December pilot](../patchsmith-repair-2026-12-15/protocol.md), which used seeded single-function extracts; this run uses real upstream maintenance changes in whole checkouts.

## Question

On real maintenance changes in three whole Python repositories, how often does each editing path return a change that passes the upstream regression tests and the project's default suite, with the same local model, brief and file hints?

## Arms

All arms use Qwen4-35B-A3B NVFP4 on Basalt 0.7.0 (`e67-qwen4`, port 8096, int8 KV, 131072 context, single running slot, reasoning effort low, server output cap 8192 tokens). No other model, no frontier calls, no substitution. If the endpoint is unavailable, collection stops.

- **P**: Patchsmith at local, unreleased commit `9d81e26` (branch `feature/aider-attribution`, two commits after public `e78b816`) via its MCP stdio server, `PS_ROUTER_MODE=local`, `PS_EDITOR=native`, harness v5, 30 turns, 30,000-token context budget. Isolated proposal; the source checkout must stay clean.
- **PA**: the same server with `PS_EDITOR=aider` and `PS_AIDER_PYTHON` pointing to a separate Python environment with aider-chat 0.86.2. One whole-file model turn using Aider's prompt and parser, Patchsmith transport, guards and verification. `files` restricts edits.
- **A**: direct Aider 0.86.2 CLI from the same environment, `--model openai/e67-qwen4` (whole edit format, repo map and lint at their defaults, thinking as served), `--no-auto-commits --yes-always --auto-test --test-cmd <trusted command>`, `--message-file`, hinted files added to the chat. It edits its disposable checkout in place.

Each arm receives byte-identical text: the ticket, `Files to change: <hints>`, `Change only those files. Do not modify tests.`, then `# Orchestrator brief` and the frozen pi brief. P and PA also receive the hints as `files` and `brief_model="pi 1.9.0 / e67-qwen4"`; A receives them as CLI file arguments. Native Patchsmith may still read and edit other files; only the Aider adapter enforces the list.

The trusted check for every arm is `histenv python -B armtest.py <case>`: the parent's versions of the case's test files, with the case's recorded environment failures deselected. Hidden upstream test changes are never in any checkout an arm or the brief writer sees.

## Cases

Sources: the 24-candidate shortlist of 15 December (Click, Rich, Marshmallow), then, for replacements, older merged PRs in the same three repositories, newest first, with 1-2 package source files of at most 26,000 bytes, at least one changed `tests/*.py` file and no other Python changes; backports and branch merges skipped. Each case is a disposable `git archive` of the merge commit's first parent with LF line endings and a single-commit history.

A case qualifies only if, in disposable snapshots with 300-second timeouts and a separate historical environment (`histenv`, no editable installs):

1. the parent..merge delta matches the PR file list and its source changes are exactly the listed files;
2. the full default suite passes at the parent once environment failures are deselected. An environment failure must fail identically before and after the upstream fix (Windows-only messages, newer Pygments output);
3. the upstream test changes alone fail at the parent, and every failing test passes with the upstream fix and did not fail before;
4. the upstream source and tests pass the listed tests and the full suite;
5. no run timed out;
6. the hinted files fit the whole-file arms: at most 7,000 Qwen tokens in total (Basalt caps every completion at 8,192), and the adapter's input estimate stays below 30,000;
7. its upstream tests do not depend on names the fix introduces unless the ticket names them;
8. it changes no function that another selected case also changes. The more recent case is kept.

The ticket is the PR title plus the linked issue text, or the PR description with implementation sections removed when no issue is linked (rules in `statements.py`). Exclusions and replacements are listed in `selection.json`.

## Briefs

pi 1.9.0 (provider `strata`, model `e67-qwen4`, `--no-context-files --no-skills --no-extensions --no-session`) writes `BRIEF.md` in a disposable snapshot with the E68 orchestrator prompt and the ticket with hints. A brief is valid if it is nonempty and pi changed no other file. One regeneration is allowed before the freeze if the first is invalid. Opus reviews each brief only for leakage and validity and does not edit it. The same brief goes to all three arms.

## Collection

One fresh process per attempt, 600 seconds including startup, then the process tree is killed. Before each attempt: `/v1/models` must report `e67-qwen4`, owner `basalt`, status `loaded`; a 64-token generation must return text; free RAM must be at least 1.5 GB. A failed gate stops collection before the launch. A started attempt without a row stops collection for inspection. No scored retry. Arm order cycles through the six permutations of (P, PA, A) by case index. Cases run in index order, one request at a time, with no other GPU work. Basalt is not restarted between cases (deviation from the restart-every-4-tasks practice of E72-E76, kept from the 15 December pilot because only about 11 GB would be free at relaunch).

## Outcome

Primary: the returned change applies to a fresh snapshot, and with the upstream test files overlaid, the case's upstream test files and the full default suite pass (environment failures deselected). Aider's own artifacts (`.aider*`, its `.gitignore` entry) are dropped before scoring and recorded. Timeouts, missing changes, unapplicable patches and failing checks are failures. Secondary, reported separately: edits outside the hints, edits to tests, returned-but-failing changes, process wall seconds (median and 90th percentile over all attempts, including startup; external scoring excluded), source checkout integrity.

Passing hidden tests is not acceptance. Human review over five working days (separate log) decides acceptability. No threshold for engine decisions is applied to this run alone; the roadmap's Q2 decision also requires the human review.

## Limits

Single run, 20 cases, three libraries, Windows only. Public code may be in the model's training data. Whole-file arms are limited to small files by construction, which favours them less than larger tasks would. Upstream tests check one accepted solution and may reject other correct behaviour. Shared machine; latency includes startup and caching.
