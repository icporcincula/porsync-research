# Original-protocol live-run readiness checkpoint

December 27, 2026. No new inference was made in this checkpoint: zero new briefs and zero new attempts under the original frozen protocol. This is operational status, not a benchmark result.

The private freeze still verifies all 846 files. The stored 300 scripted checks over 50 cases verify again, including agreement with 216 earlier rows and seven historical checker-transport retries. Existing mocked checker-transport and fabricated-data analysis selftests pass. Containers were not rerun.

The current record already contains [a completed follow-up on the same 50 cases](../patchsmith-gate-followups-2026-12-27/README.md), with changed product/settings, file hints, check feedback, brief acceptance and timeout rules. Those 150 attempts are not an execution of the original protocol. Any original-settings run would now use previously exposed cases; the historical no-model-run statement is not current readiness information. The prior results and labels are unchanged.

Preflight could not validate restricted execution because Docker's Linux engine was stopped. Host memory fluctuated, and the running Basalt server had recently logged a critical low-RAM warning. No services were restarted and no unrelated work was interrupted. Model identity and hashes were recorded privately, without an inference probe.

An initial second-agent static review found partial behavioral coverage in some trusted reproducers. It is not a completed independent admission audit or human review. Original issue pages were not independently checked. Author exposure to reference fixes, timeout-only parent failure, upstream-test coverage and the later report's two label ambiguities remain limitations. No case was changed, excluded or relabeled.

Remaining before live use: reconcile the completed follow-up with the requested repeat; establish dedicated runtime ownership and sufficient memory; verify the pinned restricted Docker checker; complete second review; implement and test the separate live launcher, including mocked model transport, hash enforcement, isolated dry run and failure handling; record the exact pi configuration hash and brief prompt. No 12-hour attempt clock has started.

Only this reduced status is released. Runtime paths, case identities, task text, reproducers, tests, briefs, patches, controller and raw logs remain private. This package cannot reproduce target-code grading. No product/default change. E39's outstanding follow-ups remain open.

## Later checkpoint, 14:38 Shanghai

Memory headroom recovered after this task's post-commit session-recording hook was stopped. Docker was started successfully. The pinned image passed a restricted smoke check, including non-root UID, cgroup memory/PID limits, zero effective capabilities, no-new-privileges, no NVIDIA devices and writable bounded tmpfs. The initial Docker blocker is resolved; the complete future live-launch path is still untested. No inference was sent.

Targeted second review independently compared the two disputed packets against frozen withheld test source. One grade additionally requires a particular slice return type; another calls a new helper absent from its issue packet. The trusted reproducers check the requested behavior instead. This can reject behaviorally valid alternative repairs, so the reviewer does not approve the frozen grade as issue-level candidate correctness. The review stopped at this material finding, rather than claiming a complete independent audit of all 50 cases. It did not inspect prior generated patches or change previous labels.

The next step is to record the scoring interpretation explicitly: an exact original-settings repeat measuring upstream-test conformance with known mismatches, or a separately versioned and reviewed issue-level grading contract. Frozen files and prior records remain unchanged. The live launcher, its mocked model-transport tests and full dry run, exact pi configuration/prompt and dedicated runtime remain pending. Zero new briefs/attempts and no attempt clock started.
