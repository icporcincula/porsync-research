# Patchsmith on real maintenance changes: first matched run

16 December 2026. Exploratory, single run, upstream tests only. Human review has not started, so nothing here says which changes a maintainer would accept.

On 20 real fixes from Click, Rich and Marshmallow, native Patchsmith v5 returned a change passing the upstream regression tests and the full default suite in 11 cases. Patchsmith with the Aider whole-file adapter passed 8 and direct Aider passed 8. All three arms used the same local model (Qwen4-35B-A3B on Basalt), the same pi brief and the same file hints. Native Patchsmith never failed a case that the adapter passed, and failed only one that direct Aider passed.

| Arm | Passed | Returned a change | Returned but failed | Timeouts | Median s | P90 s |
|---|---:|---:|---:|---:|---:|---:|
| Patchsmith native v5 | 11/20 | 17 | 6 | 0 | 9.5 | 21.9 |
| Patchsmith + Aider whole-file adapter | 8/20 | 14 | 6 | 0 | 19.7 | 25.0 |
| Direct Aider 0.86.2 CLI | 8/20 | 20 | 12 | 4 | 48.1 | 600.1 |

Six cases passed in every arm and eight in none. Case by case, native Patchsmith passed three that the adapter failed and four that direct Aider failed. The adapter passed none that native failed and two that direct Aider failed. Direct Aider passed one that native failed (4076) and two that the adapter failed. With 20 cases and one run these differences are small; no superiority claim follows.

## What the arms did differently

**Native Patchsmith returned no proposal in three cases.** On the Rich zero-width-joiner case (3953) it reached the 30-turn limit. In 4076 the model stopped deliberately, reporting that the requested behaviour breaks three existing visible tests. In 2909 its change failed one visible test, so no proposal was saved. The stop cost it 4076, where upstream had changed those tests along with the behaviour (see the design defect below). Its six returned-but-failed changes passed the visible check but missed upstream expectations.

**The Aider adapter's single whole-file turn left no room to recover.** It returned nothing in six cases. Four one-turn edits failed the visible check (a broken regex, an attribute error, wrong outputs) and were refused. Two replies (3894, 2909) had a code fence without a filename, which Aider's parser rejects. Every refused attempt left the checkout untouched.

**Direct Aider always returned something, including the 12 failures.** Its auto-test loop can retry, but it keeps the last edit when tests fail. Four attempts timed out after the work was done. Each edit passed its tests, and then the CLI hung at exit when its chat summarizer failed during interpreter shutdown. The frozen protocol counts those as failures; counting them would give direct Aider 12/20. It rewrote 19 of its 20 edited files with Windows CRLF line endings, so the median raw diff was 734 changed lines for a median of 12.5 real changes. In 4076 it also created three files named after Tagalog words from the model's prose (`Maaari`, `i-verify`, `mong`), because the whole-file parser treated a sentence as a file listing. It also adds files the brief names, including test files, to the chat; no test edits survived.

Patchsmith left every source checkout clean in all 40 of its attempts. Patchsmith arms made no edits outside the hints. The Aider adapter preserved each file's line endings.

## A design defect found after collection

In five cases (2909, 3504, 3865, 3902, 4076) the upstream fix itself fails the trusted visible check, because upstream changed or removed existing tests with the behaviour. Validation checked the fix against the upstream tests and the full suite, but not against the parent's visible tests. A tool that requires the visible check to pass would reject the reference fix. Other implementations might satisfy both checks. Direct Aider retained an edit on 4076 that passed the upstream evaluation despite the conflict. The frozen primary result above includes them. Excluding them after the fact gives 11/15, 8/15 and 7/15, the same order. A future protocol should require the reference fix to pass the trusted command or supply a different trusted command for such cases.

## How the cases were chosen

The 24-candidate shortlist of 15 December was validated in disposable `git archive` snapshots with LF line endings and no history, using a separate Python environment and 300-second timeouts. Twenty passed: the parent suite passes, the upstream test changes alone fail attributably, and the upstream fix passes. 3140 (fix already in the parent), 3937 (no failing test), and 3772 and 4006 (tests hang instead of failing) were excluded. A further screen measured actual Qwen tokens, because Basalt caps every completion at 8,192 tokens and the whole-file arms must re-emit each file. It removed 3769, 3777 and 3935, which exceed 7,000 tokens. The same rules applied newest-first to older merged PRs in the three repositories gave 3493, 3466 and 3434. Pre-existing failures that fail identically before and after the fix were deselected and recorded: Rich syntax highlighting with a newer Pygments, a Windows datetime message in Marshmallow. Details are in [selection.json](selection.json) and the [protocol](protocol.md).

Tickets are the upstream issue text, or the PR description without implementation sections. pi 1.9.0 wrote one brief per case; all 20 were valid on the first attempt, and Opus checked them for leakage without editing them. Opus coordinated and never acted as a subject. The case records, protocol and runner were hashed at freeze (00:32, 16 December) before any scored attempt. All 60 attempts ran in one detached session with health checks before each. There were no infrastructure stops and no retries.

## Limits

One run, 20 cases, three Python libraries, Windows only. Upstream tests accept one solution and may reject others. Whole-file arms are limited to files under about 7,000 tokens. Public code may be in the model's training data. Basalt was not restarted between cases. Timing includes process startup and a shared machine. Direct Aider had its own repo map and thinking as served; the adapter used one turn without thinking. Those differences are part of what each arm is.

## Human review

Five working days of blinded review are prepared but not started. The 51 applied changes are in random order, with arm, tool artifacts and line-ending rewrites hidden, and the decisions are the owner's. Acceptance, not test passes, feeds the roadmap's Q2 engine decision.

## Recheck

`python analyze.py rows.json` recomputes the outcome tables and paired counts. Add `--exclude 2909,3504,3865,3902,4076` for the post-hoc sensitivity table. [Provenance](PROVENANCE.json) lists hashes and what is withheld. Raw logs, diffs, briefs, prompts, task statements, review packets and the runner stay private.
