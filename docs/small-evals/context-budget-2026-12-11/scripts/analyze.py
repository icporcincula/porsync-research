"""Offline reanalysis of the harness-input-budget study from the reduced rows; Python 3 standard library only, no inference.

Same task-clustered paired percentile bootstrap as the private driver (10,000 resamples, seed 7602).
Run from the package directory:  python -B scripts/analyze.py
Compares the recomputed values with the saved analysis.json (never modified).
"""
import json
import random
import statistics as S
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SEED = 7602
ARMS = ["B8", "B16", "B30", "B60"]


def boot(vals, stat, n=10000, seed=SEED):
    rng = random.Random(seed)
    k = len(vals)
    d = sorted(stat([vals[rng.randrange(k)] for _ in range(k)]) for _ in range(n))
    d = [x for x in d if x == x]
    return round(d[int(.025 * len(d))], 3), round(d[int(.975 * len(d))], 3)


def analyze():
    rows = [json.loads(x) for x in (BASE / "rows.jsonl").read_text(encoding="utf-8").splitlines()]
    tasks = sorted({r["task_id"] for r in rows})
    have = [a for a in ARMS if any(r["e76_arm"] == a for r in rows)]
    pt = {t: {a: [r for r in rows if r["task_id"] == t and r["e76_arm"] == a] for a in ARMS} for t in tasks}

    def rate(sample, a):
        n = sum(len(pt[t][a]) for t in sample)
        return sum(1 for t in sample for r in pt[t][a] if r.get("success")) / n if n else float("nan")
    arm = lambda a: [r for r in rows if r["e76_arm"] == a]
    res = {"n_rows": {a: sum(len(pt[t][a]) for t in tasks) for a in have},
           "pass_rate": {a: round(rate(tasks, a), 3) for a in have},
           "median_secs": {a: round(S.median(r["task_seconds"] for r in arm(a)), 1) for a in have},
           "median_turns": {a: S.median(r["turns"] for r in arm(a)) for a in have},
           "median_max_prompt_tokens": {a: S.median(r.get("max_prompt_tokens") or 0 for r in arm(a)) for a in have},
           "mean_compactions": {a: round(S.mean(r.get("compactions") or 0 for r in arm(a)), 2) for a in have},
           "attempts_with_compaction": {a: sum(1 for r in arm(a) if (r.get("compactions") or 0) > 0) for a in have},
           "median_initial_context_est": {a: S.median(r.get("initial_context_est") or 0 for r in arm(a)) for a in have},
           "context_budget_stops": {a: sum(1 for r in arm(a) if r.get("reason") == "context_budget") for a in have},
           "failure_codes": {a: {} for a in have}, "diff_vs_B30": {}}
    for r in rows:
        c = res["failure_codes"][r["e76_arm"]]
        c[r["failure_code"]] = c.get(r["failure_code"], 0) + 1
    if "B30" in have:
        for a in have:
            if a != "B30":
                f = lambda smp, a=a: rate(smp, a) - rate(smp, "B30")
                res["diff_vs_B30"][a] = [round(f(tasks), 3), boot(tasks, f)]
    return res


if __name__ == "__main__":
    got = analyze()
    saved = json.loads((BASE / "analysis.json").read_text(encoding="utf-8"))
    assert json.loads(json.dumps(got)) == saved, (got, saved)
    print(json.dumps(got, indent=1))
    print("OK: recomputed analysis equals the saved analysis.json")
