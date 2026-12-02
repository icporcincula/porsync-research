"""E62 confirmation stage: schedule, row accounting and paired task-cluster analysis. Offline only.

No network, GPU or model access. The decision rule below is PROPOSED and UNFROZEN until a plan file records
its SHA-256 and the user gives a separate go for the 144-attempt run.

Design: 3 arms x 24 tasks x 2 repeats = 144 attempts, arm-blocked (one server load per block) in the order
A1 B1 C1 C2 B2 A2; repeat 2 reverses the task order. Primary endpoint: verified tasks per hour, with failed
attempts counted in the time. Inference: resample the 24 TASKS (clusters) with replacement, 10,000 times,
seed 6262, 95% percentile intervals.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import sys
from pathlib import Path

ARMS = ("A", "B", "C")
BLOCK_PLAN = (("A", 1), ("B", 1), ("C", 1), ("C", 2), ("B", 2), ("A", 2))
SEED = 6262
RESAMPLES = 10_000
STATUSES = {"completed", "timeout", "error", "resource_stop", "interrupted"}
# (label, numerator arm, denominator arm); B/C are compared with the llama.cpp baseline A, C with B for KV type.
CONTRASTS = (("B_vs_A", "B", "A"), ("C_vs_A", "C", "A"), ("C_vs_B", "C", "B"))
RATIO_MARGIN = 1.10      # throughput-ratio lower bound must exceed this for `promising`
ACCURACY_MARGIN = -0.05  # accuracy-difference lower bound must be at least this
ATTEMPT_CAP_S = 1200


def task_order(task_ids, repeat, seed=SEED):
    ids = sorted(task_ids)
    random.Random(f"{seed}:order").shuffle(ids)
    return ids if repeat == 1 else ids[::-1]


def schedule(task_ids, seed=SEED):
    if len(task_ids) != len(set(task_ids)):
        raise ValueError("duplicate task ids")
    rows = []
    for block, (arm, repeat) in enumerate(BLOCK_PLAN, 1):
        for pos, tid in enumerate(task_order(task_ids, repeat, seed), 1):
            rows.append({"key": f"conf:{arm}:r{repeat}:{tid}", "arm": arm, "repeat": repeat, "task_id": tid,
                         "block": block, "position": pos, "sequence": len(rows) + 1})
    return rows


def validate_rows(task_ids, rows):
    """Return (per_task, missing_keys, censored_count). Raises on anything structurally wrong."""
    planned = {r["key"]: r for r in schedule(task_ids)}
    seen, per_task, censored = set(), {}, 0
    for row in rows:
        key = row["key"]
        if key not in planned or key in seen:
            raise ValueError(f"unexpected or duplicate attempt: {key}")
        seen.add(key)
        spec = planned[key]
        for field in ("arm", "repeat", "task_id"):
            if row[field] != spec[field]:
                raise ValueError(f"schedule mismatch: {key}/{field}")
        sec = row["seconds"]
        if isinstance(sec, bool) or not isinstance(sec, (int, float)) or not math.isfinite(sec) or sec <= 0:
            raise ValueError("seconds must be finite and positive, failures included")
        if row["status"] not in STATUSES:
            raise ValueError(f"invalid status: {row['status']}")
        if type(row["success"]) is not bool or (row["success"] and row["status"] != "completed"):
            raise ValueError("only completed attempts can succeed; success must be boolean")
        censored += row["status"] in {"resource_stop", "interrupted"}
        cell = per_task.setdefault(row["task_id"], {}).setdefault(row["arm"], [0, 0.0])
        cell[0] += int(row["success"])
        cell[1] += sec
    return per_task, sorted(set(planned) - seen), censored


def _rate(successes, seconds):
    if seconds <= 0:
        return math.nan
    return 3600.0 * successes / seconds


def _ratio(num, den):
    if math.isnan(num) or math.isnan(den):
        return math.nan
    if den == 0:
        return math.inf if num > 0 else math.nan
    return num / den


def _pct(values, q):
    values = sorted(values)
    idx = (len(values) - 1) * q
    lo, hi = int(math.floor(idx)), int(math.ceil(idx))
    if values[lo] == values[hi]:
        return values[lo]
    return values[lo] + (values[hi] - values[lo]) * (idx - lo)


def classify(ratio_ci, acc_ci):
    """Proposed rule. Order matters: a credible accuracy loss or slowdown beats `promising`."""
    if acc_ci[1] < ACCURACY_MARGIN:
        return "accuracy_loss"
    if ratio_ci[1] < 1.0:
        return "slower"
    if ratio_ci[0] > RATIO_MARGIN and acc_ci[0] >= ACCURACY_MARGIN:
        return "promising"
    return "inconclusive"


def analyze(task_ids, rows, resamples=RESAMPLES, seed=SEED):
    per_task, missing, censored = validate_rows(task_ids, rows)
    if missing or censored:
        return {"study": "E62", "stage": "confirmation", "accounting": "incomplete", "decision": "incomplete",
                "planned": len(schedule(task_ids)), "observed": len(rows), "missing": missing, "censored": censored}
    ids = sorted(task_ids)
    n = len(ids)
    reps = 2

    def arm_totals(sample, arm):
        s = sum(per_task[t][arm][0] for t in sample)
        sec = sum(per_task[t][arm][1] for t in sample)
        return s, sec

    point = {a: {"successes": arm_totals(ids, a)[0], "attempts": n * reps,
                 "seconds": round(arm_totals(ids, a)[1], 3),
                 "verified_tasks_per_hour": _rate(*arm_totals(ids, a))} for a in ARMS}
    rng = random.Random(seed)
    boots = {c[0]: {"ratio": [], "acc": []} for c in CONTRASTS}
    invalid = {c[0]: 0 for c in CONTRASTS}
    for _ in range(resamples):
        sample = [ids[rng.randrange(n)] for _ in range(n)]
        tot = {a: arm_totals(sample, a) for a in ARMS}
        for label, num, den in CONTRASTS:
            r = _ratio(_rate(*tot[num]), _rate(*tot[den]))
            if math.isnan(r):
                invalid[label] += 1
                continue
            boots[label]["ratio"].append(r)
            boots[label]["acc"].append((tot[num][0] - tot[den][0]) / (n * reps))
    contrasts = {}
    for label, num, den in CONTRASTS:
        b = boots[label]
        if len(b["ratio"]) < 0.95 * resamples:
            contrasts[label] = {"decision": "inconclusive", "invalid_resamples": invalid[label],
                                "note": "too many undefined ratios"}
            continue
        ratio_ci = (_pct(b["ratio"], 0.025), _pct(b["ratio"], 0.975))
        acc_ci = (_pct(b["acc"], 0.025), _pct(b["acc"], 0.975))
        pr = _ratio(point[num]["verified_tasks_per_hour"], point[den]["verified_tasks_per_hour"])
        contrasts[label] = {"throughput_ratio": pr, "throughput_ratio_ci95": ratio_ci,
                            "accuracy_difference": (point[num]["successes"] - point[den]["successes"]) / (n * reps),
                            "accuracy_difference_ci95": acc_ci, "invalid_resamples": invalid[label],
                            "decision": classify(ratio_ci, acc_ci)}
    return {"study": "E62", "stage": "confirmation", "accounting": "complete", "tasks": n, "attempts": len(rows),
            "resamples": resamples, "seed": seed, "rule_status": "proposed_unfrozen",
            "arms": point, "contrasts": contrasts,
            "label": "auto-accepted (test-verified); primary endpoint verified tasks/hour including failed attempts"}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("command", choices=["schedule", "analyze"])
    ap.add_argument("--tasks", type=Path, required=True, help="fixtures.json from e62_pool --materialize")
    ap.add_argument("--rows", type=Path, help="JSONL of finished attempts (analyze only)")
    a = ap.parse_args()
    ids = json.loads(a.tasks.read_text(encoding="utf-8"))["task_ids_sorted"]
    if a.command == "schedule":
        print(json.dumps({"execution_authorized": False, "attempts": schedule(ids)}, indent=1))
        return
    if not a.rows:
        ap.error("analyze needs --rows")
    rows = [json.loads(ln) for ln in a.rows.read_text(encoding="utf-8").splitlines() if ln.strip()]
    print(json.dumps(analyze(ids, rows), indent=1, default=str))


if __name__ == "__main__":
    sys.exit(main())
