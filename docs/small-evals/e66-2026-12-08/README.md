# E66: stopped, incomplete study; no comparative claim

Prepared locally on 2026-12-08 for reviewed publication. This package records collection status and methods, not a FreeHand-versus-Patchsmith result. It does not imply that publication has happened.

E66 stopped by the user's decision at **224 of 256 planned Stage B rows**. The first server restart before block 8 (Inkling) timed out after **400 s** and was not retried. Block 8 and all corrective Patchsmith v5 reruns were never run. The user stopped because the question they wanted answered was E68, not E66; stopping is not a model or harness failure.

## Why the intended comparison cannot be reported

The Patchsmith launcher `ct_ps.py` never set `PS_HARNESS=v5`. **All 128 recorded Patchsmith rows used the base harness**, not the intended v5. They remain a separate historical record; changing a label cannot repair them. The FreeHand rows retain their identity, but do not supply the intended complete, matched comparison. No lift, non-lift, equivalence, accuracy ranking or throughput claim is made.

The 2026-12-07 corrective launcher set `PS_HARNESS=v5`, `PS_MAX_TURNS=30`, `PS_CTX_BUDGET=30000`, with a separate output root. It produced no v5 rows. The amendment also disclosed an unchecked client difference: Patchsmith's own client used temperature 0 and thinking off, unlike E52's in-process wrapper (sampler 1.0/0.95/20, thinking per arm). This is a qualification of a planned rerun, not a measured effect.

## Descriptive collection accounting

| Effective harness | Bonsai rows | Inkling rows | Total |
| --- | ---: | ---: | ---: |
| FreeHand | 64 | 32 | 96 |
| Patchsmith base, misconfigured intended-v5 arm | 64 | 64 | 128 |
| Corrective Patchsmith v5 rerun | 0 | 0 | 0 |
| Original matrix recorded | 128 | 96 | 224 |

The missing original cell is Inkling / FreeHand / repeat 2: 32 rows. Seven original cells each contain 32 rows. The denominator 256 belongs to the original matrix; the planned 128-row corrective v5 rerun would be a separate cohort. Counts were recomputed offline from the private saved ledger. No outcomes, success rates or timing summaries are released.

## Records and their limits

- [Protocol draft](protocol-draft.md): historical, prospective and unfrozen where stated; redacted copy, superseded in execution details by the freeze and amendments.
- [Stage A compatibility](stage-a-compatibility.md): development only; one trivial synthetic fixture, not scored evidence or a matched OS comparison.
- [Stage B freeze and amendments](stage-b-freeze-record.md): retains reboot/resume, defect, corrective plan and final stop chronology; private task details removed.
- [Collection counts](collection-counts.json): aggregate accounting only.
- [Provenance](provenance.json): original byte hashes, redactions, withheld sources and selected released-file hashes.
- [Offline verifier](verify.py): checks selected bytes and count arithmetic only; never calls a model or scorer.

Run `python -B docs/small-evals/e66-2026-12-08/verify.py` from the public repository root, or invoke the verifier by its absolute path.

## What stopping taught us

The freeze intended v5, but a missing selector made the actual treatment different. A future study should verify and save the effective harness and client configuration before scored collection, rather than relying on a launcher's name. Long serialized runs also need an explicit infrastructure interruption policy: this record includes a Windows-update reboot after 159 rows, a pause at 195, and the final stop at 224. These are method lessons and recommendations, not evidence that a harness wins or that a repair works.

Any renewed comparison would need separate authorization, checked effective configuration, a new prospective amendment and the missing/corrected collection. No further work is scheduled. E39's unresolved follow-ups remain separate; no router or default change follows from E66.

## Privacy, rights and reproduction boundary

Raw prompts, the private task pool, hidden tests, fixtures, reference/wrong solutions, authoring prompts, task IDs, row tails, full rows, generated code, transcripts, logs and private paths stay private. No third-party source, figures, weights or binaries are redistributed. Source hashes identify retained private originals; they do not certify historical runtime state. Stage A compatibility figures are historical observations, not fresh checks.

The package permits arithmetic and file-identity checks only. It cannot reproduce inference, independently rescore patches or evaluate the proposed comparison. Selected author-created records are redacted deliberately; no blanket license to private or third-party material is implied. Credit: Microsoft FreeHand, the Inkling and PrismML/Bonsai teams, llama.cpp contributors and Patchsmith. No new model run, GPU, paid API or server action was used for preparation.
