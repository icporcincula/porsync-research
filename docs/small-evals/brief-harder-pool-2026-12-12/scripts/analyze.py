"""Offline reanalysis of the t74x and t75x brief-vs-no-brief development evals from the reduced rows.

Python 3 standard library only, no inference. Same task-clustered paired percentile bootstrap as the private driver
(10,000 resamples, seed 7302; task unit = pass rate over the repeats; P minus N). Run from the package directory:
    python -B scripts/analyze.py
Writes nothing; prints the recomputed analysis and checks it against analysis.json.
"""
import json
import random
import statistics as S
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SEED = 7302
POOLS = ["t74x", "t75x"]


def boot(vals, stat, n=10000, seed=SEED):
    rng = random.Random(seed)
    k = len(vals)
    d = sorted(stat([vals[rng.randrange(k)] for _ in range(k)]) for _ in range(n))
    return d[int(0.025 * n)], d[int(0.975 * n) - 1]


def analyze_pool(pool):
    rows = [json.loads(x) for x in (BASE / f"rows-{pool}.jsonl").read_text(encoding="utf-8").splitlines()]
    succ = {(r["rep"], r["arm"], r["task_id"]): bool(r["success"]) for r in rows}
    tier = {r["task_id"]: r["tier"] for r in rows}
    tids = sorted({t for _, _, t in succ})
    reps = sorted({r for r, _, _ in succ})
    tiers = sorted(set(tier.values()))
    res = {"n_tasks": len(tids), "repeats": reps,
           "successes": {a: sum(v for (r, arm, t), v in succ.items() if arm == a) for a in ("N", "P")},
           "attempts": {a: sum(1 for (r, arm, t) in succ if arm == a) for a in ("N", "P")}}
    res["by_tier"] = {ti: {a: [sum(v for (r, arm, t), v in succ.items() if arm == a and tier[t] == ti),
                               sum(1 for (r, arm, t) in succ if arm == a and tier[t] == ti)] for a in ("N", "P")}
                      for ti in tiers}

    def rate(a, t):
        v = [succ.get((r, a, t)) for r in reps]
        return None if any(x is None for x in v) else sum(v) / len(v)

    def contrast(ids):
        d = [(rate("P", t), rate("N", t)) for t in ids if rate("P", t) is not None and rate("N", t) is not None]
        diff = lambda xs: sum(x - y for x, y in xs) / len(xs)
        lo, hi = boot(d, diff)
        return {"n_tasks": len(d), "point": round(diff(d), 3), "ci95": [round(lo, 3), round(hi, 3)]}

    res["P-N"] = contrast(tids)
    res["P-N_by_tier"] = {ti: contrast([t for t in tids if tier[t] == ti]) for ti in tiers}
    res["median_task_seconds"] = {a: S.median(r["task_seconds"] for r in rows if r["arm"] == a) for a in ("N", "P")}
    pt = {t: (round(sum(succ[(r, "N", t)] for r in reps)), round(sum(succ[(r, "P", t)] for r in reps))) for t in tids}
    res["per_task"] = {"P_ahead": sum(1 for n, p in pt.values() if p > n), "N_ahead": sum(1 for n, p in pt.values() if n > p),
                       "tied": sum(1 for n, p in pt.values() if n == p),
                       "zero_of_all_in_both_arms": sum(1 for n, p in pt.values() if n == 0 and p == 0),
                       "all_in_both_arms": sum(1 for n, p in pt.values() if n == len(reps) and p == len(reps))}
    codes = {}
    for r in rows:
        k = f'{r["arm"]}:{r["failure_code"]}'
        codes[k] = codes.get(k, 0) + 1
    res["outcome_codes"] = dict(sorted(codes.items()))
    return res


if __name__ == "__main__":
    got = {p: analyze_pool(p) for p in POOLS}
    saved = json.loads((BASE / "analysis.json").read_text(encoding="utf-8"))
    assert json.loads(json.dumps(got)) == saved, "recomputed analysis differs from analysis.json"
    print(json.dumps(got, indent=1))
