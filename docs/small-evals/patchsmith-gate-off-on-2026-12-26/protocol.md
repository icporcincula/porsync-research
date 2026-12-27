# Verification gate OFF vs ON: frozen protocol, 23 December 2026

Question: with the daily Qwen4 pi + Patchsmith v5 workflow, does the completion gate cut wrong patches that are
handed over as done, and does it cost correct ones? Exploratory. No default changes automatically on any result.

**Units.** 40 sealed synthetic multi-file Python tasks x 3 repeats x 2 arms = 240, order in manifest.json (seed 1222,
pairs adjacent, arm order balanced 60/60). The 4 reserves are not used. Task contents stay unread by the operator.

**Both arms.** Fresh clone, Qwen4-35B-A3B NVFP4 on Basalt v0.7.0 from the unchanged logon launcher (port 8096, `e67-qwen4`,
context 131072). pi writes its own brief in every unit (no brief is shared), then the installed Patchsmith
0.4.0-alpha.3.local2 implements: v5, native editor, strict files, 30 turns, 30,000 budget, recovery 0. Limits: pi 1500 s, Patchsmith 600 s.

**Only difference.** `gate_off`: PS_VERIFICATION_GATE=0 and no owner check configured; Patchsmith still requires the visible suite.
`gate_on`: PS_VERIFICATION_GATE=1 with the task's owner check and signature; the check must fail on the base, then the check
and the suite must pass on the final patch. With recovery 0 the model is never told a check failed, so the gate can only
withhold patches. It cannot repair them. Any ON gain in correct patches is run-to-run variation.

**Isolation.** Working folders have neutral names. pi may read only its clone; Patchsmith only its worktree. The check file
exists only while a gated Patchsmith process runs, outside every clone. Hidden tests are opened only by the scorer, after all
240 units are finished and the model server is stopped. The operator sees statuses and times during the run, no correctness.

**Outcomes.** Accepted: Patchsmith returned done with a saved patch. Correct: accepted, and `pool.py judge` passes (applies, scope,
visible, hidden). False acceptance: accepted and not correct. Everything else is not accepted. Timeouts, missing briefs and
Patchsmith errors count as not accepted. A judge timeout counts as not correct. No scored retries.

**Primary analysis.** Per task, mean over 3 repeats of ON minus OFF; mean over 40 tasks; 95% percentile bootstrap over tasks
(10,000, seed 1222), for (A) false acceptances and (B) correct patches.
- A below 0 throughout and B's lower bound above -0.10: fewer false acceptances without material loss.
- A below 0 throughout, B not: fewer false acceptances, possible lost fixes.
- A above 0 throughout: more false acceptances. Otherwise: not shown.

**Also reported.** Coverage, precision, repeats, outcome reasons, time, turns, tokens, seconds per correct patch (pi plus Patchsmith,
gate checks included, hidden scoring and pool setup excluded). Same-patch analysis: the owner check and suite applied afterwards to every accepted OFF
patch, giving the gate's effect without run-to-run variation. Sensitivity without the 16 tasks on previously used topics.

**Server and infrastructure.** Restart every 10 units (5 pairs) with one fixed non-task warm-up request. An attempt broken by the server or
harness is kept in interrupted/ and rerun once from zero; a second failure halts the run. Pins are checked at every restart.

**Limits known now.** One author, invented small packages, one model, one machine. Owner checks were written by the task author with
knowledge of the defect, which is favourable to the gate. Repeats at temperature 0 are not independent; tasks are the unit of inference.
