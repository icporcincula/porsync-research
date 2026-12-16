"""Offline re-analysis of the E80 holdout from the reduced results file alone (Python standard library only).

    python e80_holdout_offline.py holdout-results.json [--check]

Per task, each arm's success rate over its graded draws (missing, infrastructure and unstable units excluded and
listed). Task-paired contrasts: primary summary_auto - v5, secondary summary_auto - summary, exploratory
summary - v5. Each reports wins/losses/ties, the mean task difference, a 95% percentile bootstrap over tasks
(10,000 draws, seed 8001) and an exact two-sided sign test. A contrast is 'supported' only if the bootstrap lower
bound is above 0. With --check, exits 1 unless the recomputation equals the saved "analysis" block.
"""
import json
import math
import random
import sys

ARMS = ["v5", "summary", "summary_auto"]
DRAWS, BOOT_DRAWS, BOOT_SEED = 3, 10000, 8001
PRIMARY, SECONDARY, EXPLORATORY = ("summary_auto", "v5"), ("summary_auto", "summary"), [("summary", "v5")]


def bootstrap(diffs, draws=BOOT_DRAWS, seed=BOOT_SEED):
    if not diffs:
        return None
    rng = random.Random(seed)
    n = len(diffs)
    means = sorted(sum(diffs[rng.randrange(n)] for _ in range(n)) / n for _ in range(draws))
    return [means[int(0.025 * draws)], means[int(0.975 * draws) - 1]]


def sign_test(wins, losses):
    n = wins + losses
    if not n:
        return None
    k = min(wins, losses)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def contrast(cells, a, b):
    diffs, paired = [], {"wins": 0, "losses": 0, "ties": 0, "tasks_excluded": []}
    for iid, arms in cells.items():
        ca, cb = arms.get(a), arms.get(b)
        if not ca or not cb or not ca["graded"] or not cb["graded"]:
            paired["tasks_excluded"].append(iid)
            continue
        d = ca["pass"] / ca["graded"] - cb["pass"] / cb["graded"]
        diffs.append(d)
        paired["wins" if d > 0 else "losses" if d < 0 else "ties"] += 1
    boot = bootstrap(diffs)
    return {"contrast": f"{a} - {b}", "tasks": len(diffs), **paired,
            "mean_task_difference": sum(diffs) / len(diffs) if diffs else None, "bootstrap_95": boot,
            "sign_test_p": sign_test(paired["wins"], paired["losses"]), "supported": bool(boot and boot[0] > 0)}


def analyze(units):
    cells, missing = {}, []
    for u in units:
        cell = cells.setdefault(u["iid"], {}).setdefault(u["arm"], {"pass": 0, "graded": 0, "draws": DRAWS})
        g = u.get("grade")
        if "missing" in u or u.get("status") != "ran" or not g or g["verdict"] in ("infra", "unstable"):
            missing.append({"unit": u["unit"], "result": u.get("status"), "grade": g["verdict"] if g else None})
            continue
        cell["graded"] += 1
        cell["pass"] += g["verdict"] == "pass"
    return {"task_rates": cells, "missing": missing, "primary": contrast(cells, *PRIMARY),
            "secondary": contrast(cells, *SECONDARY), "exploratory": [contrast(cells, a, b) for a, b in EXPLORATORY],
            "informative_tasks": sum(1 for arms in cells.values()
                                     if len({(c["pass"], c["graded"]) for c in arms.values()}) > 1)}


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    data = json.load(open(argv[0], encoding="utf-8"))
    res = analyze(data["units"])
    for k in ("primary", "secondary"):
        print(json.dumps(res[k]))
    for c in res["exploratory"]:
        print(json.dumps(c))
    print("informative tasks:", res["informative_tasks"], " missing units:", len(res["missing"]))
    print("task pass counts (pass/graded):")
    for iid, arms in res["task_rates"].items():
        print(" ", iid, " ".join(f"{x}={arms[x]['pass']}/{arms[x]['graded']}" for x in ARMS if x in arms))
    if "--check" in argv:
        saved = data["analysis"]
        keys = ("task_rates", "missing", "primary", "secondary", "exploratory", "informative_tasks")
        bad = [k for k in keys if json.loads(json.dumps(saved[k])) != json.loads(json.dumps(res[k]))]
        print("check:", "OK, matches the saved analysis" if not bad else f"MISMATCH in {bad}")
        return 1 if bad else 0
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
