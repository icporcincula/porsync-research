# porsync-eval

Small standard-library package for offline analysis of released success labels.
It validates balanced repeated trials, tallies recorded failure codes (including
success), computes paired task bootstrap intervals and checks non-inferiority.
It also builds and checks SHA-256 file lists. It does no inference, scoring,
scheduling, network access or telemetry.

## Reproduce E76 and E73

From the root of a fresh checkout containing this package, use Python 3.12
and a new virtual environment. On Windows PowerShell run

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install pytest
.venv/Scripts/pytest packages/porsync-eval
```

On macOS or Linux use `.venv/bin/python` and `.venv/bin/pytest`.
For just the acceptance checks add `-k "e76 or e73" -v` to the pytest command.
After pytest is installed, all checks work offline. Pytest imports from
`src` directly. To use the library elsewhere install with
`python -m pip install ./packages/porsync-eval` in your environment.

Each test checks the study's FILES.json and recomputes **all** fields of
analysis.json from public inputs. No study script is invoked. Both use
10,000 draws of sorted task IDs with replacement, keeping arms and repeats
together. Each contrast restarts Python's random.Random with the plan seed.
Point estimates and endpoints are compared exactly at published precision.

* E76, context-budget-2026-12-11, seed 7602. The pooled method subtracts
  arm pass rates. Its zero-based endpoint indices are 250 and 9750.
  The plan's pool description says 32, while both repeat lists contain
  72 tasks and agree with the 576 rows. Validation uses the explicit lists.
* E73, brief-writer-larger-pool-2026-12-10, seed 7302. The task method
  averages paired differences in within-task success rates. Its indices are
  250 and 9749. The P minus O result is +0.028 with 95% interval
  [−0.065, +0.120]. The released brief-steps.jsonl supplies validity and
  weight summaries unavailable in the 648 trial rows.

## Library

```python
from pathlib import Path
import porsync_eval as pe

folder = Path("docs/small-evals/brief-writer-larger-pool-2026-12-10")
plan, rows = pe.load_study(folder, "study_arm")
diff = pe.paired_bootstrap(rows, "study_arm", "P", "O", seed=plan["analysis_seed"])
print(diff, pe.noninferior(diff["ci95"][0], margin=0.10))
print(pe.failure_counts(rows, "study_arm"))
```

The loader requires a common task set in repeat1 through repeatN, one
boolean success per (rep, arm, task_id), and every planned arm. It checks
membership, not execution order. Use validated rows or complete task subsets.
Non-inferiority includes equality at the negative margin. Reporting and
additional decision rules remain study-specific.

`make_manifest(root, paths)` returns a JSON-ready FILES.json document for
explicit relative paths. Pass `metadata=existing_manifest` to build a
MANIFEST.json document preserving provenance and replacing only the files
list. Serialize with `json.dumps` when needed. No files are written by the
library. `check_manifest(path)` returns the number of listed files checked
or raises on error. It checks byte hashes, not provenance or unlisted files.

Other designs require separate analysis. E66 resamples families, E68 has
single-repeat phase plans, the pi harness splits phases, brief review
derives a conditional arm, and speculative decoding uses phase throughput
ratios. E40 uses CSV trials. These are outside the two reproduction checks.
