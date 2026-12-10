"""Offline reanalysis of the speculative-decoding study from the reduced rows; Python 3 standard library only, no inference.

Same task-clustered paired percentile bootstrap as the private driver (10,000 resamples, seed 7402).
Run from the package directory:  python -B scripts/analyze.py
Compares the recomputed values with the saved analysis.json (never modified).
"""
import json
import random
import statistics as S
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SEED = 7402


def lines(name):
    return [json.loads(x) for x in (BASE / name).read_text(encoding="utf-8").splitlines()]


def boot(vals, stat, n=10000, seed=SEED):
    rng = random.Random(seed)
    k = len(vals)
    d = sorted(stat([vals[rng.randrange(k)] for _ in range(k)]) for _ in range(n))
    d = [x for x in d if x == x]
    return round(d[int(.025 * len(d))], 3), round(d[int(.975 * len(d))], 3)


def analyze():
    rows = lines("rows.jsonl")
    ph = lines("phases.jsonl")
    tasks = sorted({r["task_id"] for r in rows})
    by = {(r["task_id"], r["e74_arm"]): [] for r in rows}
    for r in rows:
        by[(r["task_id"], r["e74_arm"])].append(r)
    startup = {a: sum(p["startup_stop_s"] for p in ph if p["arm"] == a) for a in "SZ"}
    n_rows = {a: sum(1 for r in rows if r["e74_arm"] == a) for a in "SZ"}
    pt = {}
    for t in tasks:
        pt[t] = {a: (sum(1 for r in by.get((t, a), []) if r.get("success")),
                     sum(r["task_seconds"] for r in by.get((t, a), [])), len(by.get((t, a), []))) for a in "SZ"}

    def tput(sample, arm):
        p = sum(pt[t][arm][0] for t in sample)
        sec = sum(pt[t][arm][1] for t in sample)
        att = sum(pt[t][arm][2] for t in sample)
        st = startup[arm] * (att / max(n_rows[arm], 1))
        return p / ((sec + st) / 3600) if sec else float("nan"), p / (sec / 3600) if sec else float("nan")

    def ratio(sample, i):
        return tput(sample, "S")[i] / tput(sample, "Z")[i]

    def succ(sample):
        n = lambda a: sum(pt[t][a][2] for t in sample)
        return sum(pt[t]["S"][0] for t in sample) / n("S") - sum(pt[t]["Z"][0] for t in sample) / n("Z")

    return {"n_rows": n_rows, "startup_stop_s": startup,
            "passes": {a: sum(pt[t][a][0] for t in tasks) for a in "SZ"},
            "task_seconds": {a: round(sum(pt[t][a][1] for t in tasks)) for a in "SZ"},
            "pass_per_h_incl_startup": {a: round(tput(tasks, a)[0], 2) for a in "SZ"},
            "pass_per_h_task_only": {a: round(tput(tasks, a)[1], 2) for a in "SZ"},
            "ratio_S_over_Z_incl_startup": [round(ratio(tasks, 0), 3), boot(tasks, lambda s: ratio(s, 0))],
            "ratio_S_over_Z_task_only": [round(ratio(tasks, 1), 3), boot(tasks, lambda s: ratio(s, 1))],
            "success_diff_S_minus_Z": [round(succ(tasks), 3), boot(tasks, succ)],
            "median_secs_per_attempt": {a: round(S.median(r["task_seconds"] for r in rows if r["e74_arm"] == a), 1) for a in "SZ"}}


if __name__ == "__main__":
    got = analyze()
    saved = json.loads((BASE / "analysis.json").read_text(encoding="utf-8"))
    assert json.loads(json.dumps(got)) == saved, (got, saved)
    print(json.dumps(got, indent=1))
    print("OK: recomputed analysis equals the saved analysis.json")
