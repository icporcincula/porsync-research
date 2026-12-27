# Protocol for the model scoring that is still missing. Draft, needs a go. 27 December 2026

**Question:** among wrong patches that pass a single reproducer, what share does one adjacent case also catch, and how many correct patches does it reject?

**Design.** Generate patches once with the gate off, then apply both checks offline to the same patch. With recovery 0 the gate runs only after
the model finishes, so this compares the two checks on identical patches and removes run-to-run variation. No retry arm.

**Cases.** Start with the 12 fresh cases whose two checks are both valid (`fresh/checks`, SHA256SUMS 7d936064...). Their fixes have not been read
by the check author. Add cases from the same pool in the same key order: the 16 that passed the filter but were not selected, then the 338 records
not yet evaluated. Never use the nine diagnosis cases or the other 41 benchmark cases for a claim.

**Check authoring, before any fix is opened.**
1. If the issue shows an input and an output, the reproducer uses that input byte for byte and compares the full output.
2. The adjacent case changes one thing only: a sibling operation, another argument form, or a boundary. It does not combine requirements.
3. A second author, who has not seen this study's fixes or results, writes the checks for at least a third of the cases.
4. Freeze and hash, then validate: the reproducer fails on buggy code and passes on fixed code; the adjacent case passes on fixed code. Invalid
   checks are dropped, counted and never repaired.

**Label audit, blind, before unblinding check results.** Two people read issue, patch and failing withheld test for every patch the withheld
tests reject. They mark it wrong, or "test demands something the issue does not state". Patches are shown without arm, check results or model name.
Disagreements go to a third person. Report results with and without the doubtful labels.

**Runs.** Qwen4 on the daily launcher, one pi brief per case, installed Patchsmith v5, 30 turns, 30,000 budget, gate off, 3 repeats per case.
Pins checked as in the earlier study. Needs the GPU. Scoring needs Docker only.

**Outcomes.** Per case, then averaged over cases, 95% bootstrap over repositories (10,000, seed 1227): share of reproducer-passing wrong patches the
adjacent case catches; share of correct patches it rejects. Also authoring minutes and the share of checks that turn out invalid.

**Proposed rule, for approval before the run.** Recommend an adjacent case only if it catches at least 25% with a lower bound above 10%, and
rejects no more than 2% of correct patches. Otherwise keep one reproducer plus review.

**Size.** Yesterday the gate accepted a wrong patch in 11 of 50 cases. Twelve cases would give about 3 such cases, which settles nothing. The
remaining pool should yield roughly 80 more usable cases (40 of 92 passed the filter, 12 of 24 got two valid checks), so about 20 such cases in
all. With no catch in 20, the one-sided upper 95% limit on the true share would be near 14%. That can rule out a large effect and cannot measure a small one.
