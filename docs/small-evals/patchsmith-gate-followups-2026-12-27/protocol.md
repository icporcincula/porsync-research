# Three follow-ups to the gate OFF vs ON study: frozen protocol, 26 December 2026

Exploratory. No default changes on any result. Model and tools for all parts: Qwen4-35B-A3B NVFP4 on Basalt v0.7.0 from the
unchanged logon launcher (port 8096, `e67-qwen4`), pi 1.9.0 for briefs, installed Patchsmith 0.4.0-alpha.3.local2 for patches:
v5, native editor, strict files, 30 turns, 30,000 budget. No substitutions. One serial model queue, order in schedule.json.

## A. Does showing the failed check and allowing one retry help?
Reused material, so an exploratory follow-up: the 40 sealed synthetic tasks and all 215 usable briefs from the original gate study, byte for byte.
Each brief runs twice from a fresh clone, adjacent, order balanced: `gate` (recovery 0) and `recovery` (PS_VERIFICATION_RECOVERY=1).
Everything else is identical. After a failed final check, `recovery` shows the model once: the failed test's name and exception
message, clipped to 1,200 characters per check, and lets it continue in the same conversation with its remaining turns. No test source,
path or hidden test is shown. The feedback comes from the owner check, so after a retry that check is no longer independent. Hidden
tests are the only independent grade.
Primary, per task mean of recovery minus gate, percentile bootstrap over tasks (10,000, seed 1226): correct patches handed over, and
wrong patches handed over (false acceptances). Label: `rescues_without_material_extra_wrong` if the correct interval is above 0 and the
wrong upper bound is below +0.10; `rescues_with_possible_extra_wrong` if only the first holds; `more_wrong_only` if the wrong interval is
above 0 and correct is not; otherwise `not_shown`.
Exact attribution: the candidate at every gate check is saved. Within the recovery arm, the candidate at the first failed check is what
recovery off would have withheld. Report retries, released, released and correct (rescue), released and wrong, still withheld, and whether
any withheld first candidate was already correct. Report seconds and turns.

## B. Why did 25 runs have no brief, and does a small remedy work?
Diagnosis was made before this freeze from event types, word counts and file names, without reading task text: all 25 second drafts were
complete but had 401 to 484 words against a limit of 399. The rejection message never says how long the draft was.
Remedy `counted`: same two tries, but the second request states the measured length and asks for about 300 words. `current` is unchanged.
Units: the 16 affected tasks x 3 repeats and the 24 other tasks x 1, both policies, adjacent, order balanced (144 runs). `current` is rerun
because the 25 were selected for failing. Then gate-on Patchsmith with recovery 0 implements from each usable brief.
Separately, the 25 saved over-length second drafts are used as written (`saved_overlong`), which shows what the cap cost. No paired claim.
Primary: usable brief, counted minus current, affected tasks, bootstrap over tasks (10,000, seed 1226). `works` if the interval is above 0.
Also: usable briefs on other tasks, correct and wrong patches, brief length, time.

## C. Real repositories
The 50 cases of the trusted recovery benchmark v1 (`tmp/ps-trusted-recovery/bench-v1`, FREEZE of 26 December 2026): merged fixes in 18
public Python repositories. No model has run on them here. Whether Qwen4 saw these fixes in training is unknown. On each, the visible
tests pass on the base, a trusted reproducer and separate withheld upstream tests fail on the base, and all pass on the upstream fix.
All of that was repeated once before this freeze (revalidation.jsonl). Checks run in Docker without network.
One brief per case, all first; then `stock` (gate off), `gate` (recovery 0) and `recovery` (1) from the same brief, cyclic order, server
restarted per case: 150 attempts. Grading: withheld upstream tests on the returned patch applied to a fresh base.
Primary: the benchmark's own analyze.py, unchanged: false completion and correct return, paired by case, bootstrap over repositories.
**Changes from its PROTOCOL.md, decided before any result:** installed local2 build and daily settings instead of its product pin and
PS_CTX_MODE=model; patches through the installed plugin entry point with the reference's production file names as the allowed `files`
list, as the daily workflow requires (this gives away the location of the fix, so the tasks are easier than from the issue alone);
reproducer feedback is reduced to test name and exception message; a brief that stays over the word cap is used as written instead of
stopping the run; the Patchsmith call limit is 1,800 s because Docker checks count toward it. A candidate is graded when it is returned
or reaches a gate check; an attempt without either counts as not correct.

## All parts
Isolation: neutral folder names; pi can read only its clone, Patchsmith only its worktree; reproducers sit outside every clone and only
while a gated process runs; hidden tests are opened only by the scorer after inference with the server stopped. The operator sees ids,
statuses and times only. Server restart every 10 units (A, B) or per case (C) with a fixed warm-up request; pins checked each time.
An attempt broken by server or harness is kept and rerun once. A second checker failure on a case removes it from the analysis in all
modes and is reported. Any other second failure halts. Timeouts, turn limits and missing briefs are outcomes.
Limits known now: one machine, one model; temperature 0 repeats are not independent; checks and reproducers were written by an AI agent
that knew the fixes, which favours the gate; no person reviewed them. No correction for several comparisons.
