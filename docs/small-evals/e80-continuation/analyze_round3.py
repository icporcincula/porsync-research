"""Offline re-analysis of E80 development round 3 from the reduced results file alone (standard library only).

    python e80_round3_offline.py round3-results.json [--check]

Recomputes per-task success rates per arm over three draws, the task-paired development contrast summary_auto - v5
(wins/losses/ties, mean, 95% bootstrap over tasks, 10,000 draws, seed 8001) and exploratory arm totals. Units that
are missing, infrastructure or unstable are excluded from rates and listed. With --check, exits 1 unless the
recomputed contrast, task rates and missing list equal the saved "analysis" block.
"""
import json
import random
import sys
from collections import Counter

ARMS = ["full", "v5", "foldback", "summary", "summary_auto", "summary_tool"]
DRAWS, BOOT_DRAWS, BOOT_SEED = 3, 10000, 8001


def bootstrap(diffs, draws=BOOT_DRAWS, seed=BOOT_SEED):
    if not diffs:
        return None
    rng = random.Random(seed)
    n = len(diffs)
    means = sorted(sum(diffs[rng.randrange(n)] for _ in range(n)) / n for _ in range(draws))
    return [means[int(0.025 * draws)], means[int(0.975 * draws) - 1]]


def analyze(units, a="summary_auto", b="v5"):
    cells, missing, tot = {}, [], {x: Counter() for x in ARMS}
    for u in units:
        cell = cells.setdefault(u["iid"], {}).setdefault(u["arm"], {"pass": 0, "graded": 0, "draws": DRAWS})
        g = u.get("grade")
        if "missing" in u or u.get("status") != "ran" or not g or g["verdict"] in ("infra", "unstable"):
            missing.append({"unit": u["unit"], "result": "missing" not in u, "grade": g["verdict"] if g else None})
            tot[u["arm"]]["missing"] += 1
            continue
        cell["graded"] += 1
        cell["pass"] += g["verdict"] == "pass"
        t = tot[u["arm"]]
        t["graded"] += 1
        t["pass"] += g["verdict"] == "pass"
        t["budget_stops"] += bool(u.get("budget_stop"))
        t["no_progress_stops"] += bool(u.get("no_progress_stop"))
        t["compactions"] += u.get("compactions", 0)
        t["tokens_est_after"] += u.get("tokens_est_after", 0)
        t["test_edit_attempts"] += u.get("test_edit_attempts", 0)
        t["repeated_identical_failed_actions"] += u.get("repeated_identical_failed_actions", 0)
        t["recall_calls"] += u.get("recall_calls", 0)
    diffs, paired = [], {"wins": 0, "losses": 0, "ties": 0, "tasks_excluded": []}
    for iid, arms in cells.items():
        ca, cb = arms.get(a), arms.get(b)
        if not ca or not cb or not ca["graded"] or not cb["graded"]:
            paired["tasks_excluded"].append(iid)
            continue
        d = ca["pass"] / ca["graded"] - cb["pass"] / cb["graded"]
        diffs.append(d)
        paired["wins" if d > 0 else "losses" if d < 0 else "ties"] += 1
    return {"contrast": f"{a} - {b}", "task_rates": cells, "arms": {k: dict(v) for k, v in tot.items()},
            "paired": paired, "mean_task_difference": sum(diffs) / len(diffs) if diffs else None,
            "bootstrap_95": bootstrap(diffs), "missing": missing}


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    data = json.load(open(argv[0], encoding="utf-8"))
    res = analyze(data["units"])
    print(json.dumps({k: res[k] for k in ("contrast", "paired", "mean_task_difference", "bootstrap_95")}, indent=1))
    print("task pass counts (pass/graded over 3 draws):")
    for iid, arms in res["task_rates"].items():
        print(" ", iid, " ".join(f"{x}={arms[x]['pass']}/{arms[x]['graded']}" for x in ARMS if x in arms))
    print("arm totals:")
    for x in ARMS:
        print(" ", x, res["arms"][x])
    print("missing units:", len(res["missing"]))
    if "--check" in argv:
        saved = data["analysis"]
        keys = ("contrast", "task_rates", "paired", "mean_task_difference", "bootstrap_95", "missing")
        bad = [k for k in keys if json.loads(json.dumps(saved[k])) != json.loads(json.dumps(res[k]))]
        print("check:", "OK, matches the saved analysis" if not bad else f"MISMATCH in {bad}")
        return 1 if bad else 0
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
