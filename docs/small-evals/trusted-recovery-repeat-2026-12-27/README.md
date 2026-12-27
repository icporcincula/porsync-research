# Trusted recovery: exact-grade conformance repeat

December 27, 2026. One repeat, 50 previously used cases, three modes, 150 retained attempts.
**These are withheld upstream-test conformance results, not issue-level correctness or unseen-case performance.**
No product, release or default change follows from this study.

## Results

Every mode has 50 attempts. `returned` means the pinned product returned status done. The frozen
field names correct_return and candidate_correct mean passing the withheld upstream tests here;
false_completion means returned done while failing those tests. They are not semantic bug labels.

| Mode | Returned done | Return passes upstream tests | Return fails upstream tests | Candidate passes upstream tests | Recovery triggered | Mean loop seconds |
|---|---:|---:|---:|---:|---:|---:|
| stock | 49 | 35 | 14 | 36 | 0 | 23.04 |
| gate | 41 | 35 | 6 | 36 | 0 | 32.55 |
| recovery | 45 | 35 | 10 | 36 | 7 | 38.91 |


| Difference, percentage points | Estimate | 95% repository-bootstrap interval |
|---|---:|---:|
| gate-stock: false_completion | -16.0 | -25.0 to -6.4 |
| gate-stock: correct_return | +0.0 | -6.1 to +5.9 |
| recovery-gate: false_completion | +8.0 | +2.0 to +15.0 |
| recovery-gate: correct_return | +0.0 | -5.9 to +6.1 |
| recovery-stock: false_completion | -8.0 | -16.1 to +0.0 |
| recovery-stock: correct_return | +0.0 | +0.0 to +0.0 |


The exact frozen analysis uses 10,000 bootstrap draws over repositories, seed 20261226. An interval
excluding zero supports the corresponding difference under the frozen rule. There is no adoption
margin and no correction for multiple comparisons. This single run does not measure repeat variation.

## What the result does and does not show

The gate returned fewer failing patches than stock (-16.0 points, 95% interval -25.0 to -6.4), with the same number of passing returns.
Recovery triggered in 7 attempts: 0 returned a passing patch, 3 returned a failing patch and
4 still returned nothing. It added no passing returns over the gate, and gave back part of the gate's benefit.

The recovery-minus-gate increase in failing returns is supported by the frozen rule, but it is **fragile**.
A post-hoc check, written after outcomes were known, drops the two cases with known grade mismatches: the
gap falls to +4.2 points, 95% interval +0.0 to +9.8. One of those two cases was also resampled after an infrastructure stop. Without those cases,
the gate-minus-stock difference is -12.5 points, 95% interval -21.6 to -2.4. Some mode differences come from attempts where recovery never
triggered, so they reflect run-to-run variation rather than recovery. All of this is in sensitivity.json.

The practical reading: this repeat gives no reason to turn recovery on. It does not reliably establish that
recovery is harmful.

## Method and collection

The original December 26 protocol, 50 cases, checker, original product pin and analysis were retained.
Native Basalt v0.7.0, e67-qwen4 (Qwen4-35B-A3B NVFP4), pi 1.9.0; Patchsmith v5, model context mode,
context budget mode, 30 turns, 30,000 tokens, attempts=1, no fallback. The product sends temperature
zero and thinking off. All 50 new pi briefs were saved once before any repair attempt and shared byte
for byte by the modes. No production-file hints were supplied. pi saw only the issue packet and parent
tree, using guarded read/ls/grep. Its final brief was saved without editing or regeneration.

Cases followed frozen manifest order; modes rotated stock/gate/recovery by case index. The server
restarted before each case, without an added inference warm-up. All target code and checks ran serially
in the pinned restricted Docker image, with no network or GPU, 1 CPU, 1 GiB, 128 PIDs, read-only root/source,
no capabilities and a non-root UID. Returned patches had to reproduce candidate bytes in a fresh parent.
The frozen checker reconstructs the parent plus changes in each case's declared production Python/stub
scope; out-of-scope edits are not included in its test run. A separate artifact audit checks complete
returned working-tree byte equality, excluding Git metadata. This grading boundary is retained unchanged.

Collection retained 150 attempts over 50 completed cases, 4 discarded outcome rows
and 5 attempt infrastructure stops. All discarded artifacts remain private and reduced discarded
rows are included. Collection wall time from attempt-clock start to final retained-results write was
10924.0 seconds, including restarts, grading and interruptions; brief generation is outside that clock.
Mean loop seconds above includes product work/checks but excludes subsequent withheld grading and restarts.
The original 12-hour attempt cap was enforced.

There were 155 repair worker launches, including 1 failed ungraded worker attempts.
The checker recorded 4 incomplete-report records, with 3 additional
container runs and 1 calls exhausting the three-run limit. These are not additional model
repair attempts. The seven historical retry records preceding this run were preserved and excluded.

The 50 shared pi invocations totaled 2900.4 seconds. Brief-phase wall time was 3166.7
seconds, including gaps/setup and the ownership-amendment pause. This shared cost is reported separately,
not assigned selectively to a mode.

During brief generation, a launcher ownership fix caused an intentional hash stop after 13 briefs.
Those briefs were retained unchanged. Prior source/freeze records were preserved, tests and the restricted
dry run repeated, and a dated amendment recorded before resuming. Zero repair attempts preceded that fix.
The restart guard now checks binary/model, alias/port and native-engine parent, refusing other instances.
WDDM telemetry includes ambient desktop processes and does not prove exclusive GPU ownership.

After the first stock attempt, a pre-gate RAM-floor stop left the case incomplete. Its successful partial
row was preserved as discarded and all three modes rerun. A dated operational amendment consistently
trims only the verified idle dedicated engine's pageable Windows working set before each mode, outside
product-loop timing. The loaded model, weights, launch arguments, cache settings and original study
settings remain unchanged; the 3 GiB launch floor and engine guards remain. Mocks, restricted Docker
dry run and a real loaded-model trim probe passed before resuming. No brief was regenerated and the
attempt clock was not reset. Cold-page costs can affect subsequent loop latency. A one-time cache
reclamation in the idle Docker distro also helped recovery; no unrelated job was stopped.

A later recovery attempt exhausted three reproducer containers with exit 137 and no complete reports.
The frozen policy classified it as infrastructure, without assigning a repair outcome. A reference control
passed the same reproducer under unchanged limits. One fresh whole-triplet retry then completed with a
different candidate, and the original partial generation was preserved. Candidate-related resource
exhaustion remains possible: this censoring/resampling under the frozen infrastructure policy is a
limitation, not evidence that the original failed candidate was correct or that the fault was repaired
by changing study settings. No brief, grade, resource limit or clock anchor was changed.

Three further interruptions followed. After 30 complete cases the controller disappeared shortly after its
supervising agent session ended; the cause is inferred from timing. All three modes of the next case (position
30) had finished and saved graded outcomes, so the frozen rule kept that case rather than rerunning it. Its
last row and completion record were written by hand after hash, order, digest and patch-byte checks, without
viewing outcomes; the worker's exit code was not observed. The first relaunch then received a console interrupt
before any model call. After 33 complete cases, the model server exited from a console interrupt of unknown
source between modes; one finished row was discarded and all three modes reran. The stop count above includes
all of these events, including the one whose case was kept. The clock was never reset.

Measured token usage is aggregated only when the client supplied the corresponding numeric field;
missing values remain null. tokens_est is the product's own accounting. Cached prompt usage and total
reported usage are not direct measures of GPU compute. Full model-pack SHA-256 was verified at freeze
and bootstrap; later guards compare size/mtime/ctime and stop on change. Code/configuration and frozen
benchmark hashes are checked throughout. Automatic expert placement and elastic int8 KV may vary with
available memory and are recorded privately per case.

## Important limitations

- The same 50 cases already ran in a changed-settings follow-up. This is a repeat on previously used material.
- Two known grades demand a return type or a new helper absent from their issue packets. The exact grade is retained
  by explicit decision; no claim of issue-level correctness is made and earlier labels are not changed.
- A full independent second admission review was explicitly waived under the protocol. A targeted second-agent
  review confirmed those mismatches; it did not review prior generated patches or establish all-case semantic validity.
- An AI author saw reference fixes before writing the packets/reproducers. Recovery feedback is not an independent
  grade. Upstream tests can miss faults or overconstrain valid alternatives.
- Repository-capped nonrandom selection, infrastructure exclusions, a timeout-only parent failure, unknown model
  training exposure, one machine/model/repeat and temperature-zero nondeterminism limit generalization.
- Record counts detect missing test result lines, not all possible lost terminal text. Checker transport reruns
  are not repair attempts. The unpublished local product pin and incompletely pinned image rebuild limit reproduction.

## Released evidence

After collection, a separate serial hidden-test repeatability audit matched 150 of 150
candidate grades and 135 of 135 returned-patch grades. It made no model requests
and changed no original labels. Any disagreements remain explicit in grade-audit.json. This is a test-grade
repeatability check, not another model repeat. Full per-test records from this fresh audit are retained
privately; they are not reconstructed copies of original grading output. Original collection saved grade
booleans and model/check transcripts, rather than complete raw withheld-test reports.

results.jsonl contains opaque case/repository labels, booleans, enums and numeric metadata. Repository grouping
is preserved for the unchanged analyzer. analysis.json, collection.json, discarded-rows.jsonl, manifest.json,
configuration.json, grade-audit.json, analyze.py, sensitivity.py, sensitivity.json, plot.py, conformance.png and provenance.json accompany it. Run `python -B analyze.py results.jsonl` to reproduce the paired
analysis, and `python -B sensitivity.py` for the post-hoc check. This reproduces saved labels, not independent target-code grading or model execution.

Raw tasks, identities, issues, source trees, reproducers, withheld tests, briefs, patches, feedback, transcripts,
runtime paths, controller and raw logs remain private. No private Git history or third-party code is mirrored.
The earlier study and original preparation record remain unchanged. E39's outstanding follow-ups remain open.
