"""Offline reanalysis of the brief-writer larger-pool study from the reduced rows; Python 3 standard library only, no inference.

Adapted from the private driver's analyze() function (same task-clustered paired percentile bootstrap, 10,000 resamples, seed 7302).
Run from the package directory:
    python -B scripts/analyze.py     # recompute and compare with the saved analysis.json
Saved analysis.json is never modified.
"""
import json
import random
import statistics as S
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SEED = 7302
TIERS = ("easy-moderate", "moderate", "hard")


def lines(name):
    return [json.loads(x) for x in (BASE / name).read_text(encoding="utf-8").splitlines()]


def boot(vals, stat, n=10000, seed=SEED):
    rng = random.Random(seed)
    k = len(vals)
    draws = sorted(stat([vals[rng.randrange(k)] for _ in range(k)]) for _ in range(n))
    return draws[int(0.025 * n)], draws[int(0.975 * n) - 1]


def analyze():
    rows = lines("rows.jsonl")
    succ = {(r["rep"], r["study_arm"], r["task_id"]): bool(r["success"]) for r in rows}
    tier = {r["task_id"]: r["tier"] for r in rows}
    recs = {(r["rep"], r["arm"], r["task_id"]): r for r in lines("brief-steps.jsonl")}
    tids = sorted({t for _, _, t in succ})
    reps = sorted({r for r, _, _ in succ})
    res = {"n_tasks": len(tids), "repeats": reps}
    res["successes"] = {a: sum(v for (r, arm, t), v in succ.items() if arm == a) for a in ("N", "P", "O")}
    res["attempts"] = {a: sum(1 for (r, arm, t) in succ if arm == a) for a in ("N", "P", "O")}
    res["by_tier"] = {ti: {a: [sum(v for (r, arm, t), v in succ.items() if arm == a and tier[t] == ti),
                               sum(1 for (r, arm, t) in succ if arm == a and tier[t] == ti)] for a in ("N", "P", "O")} for ti in TIERS}

    def rate(arm, t):
        vals = [succ.get((r, arm, t)) for r in reps]
        return None if any(v is None for v in vals) else sum(vals) / len(vals)

    def contrast(a, b, subset=None):
        ids = [t for t in tids if subset is None or tier[t] in subset]
        d = [(rate(a, t), rate(b, t)) for t in ids if rate(a, t) is not None and rate(b, t) is not None]
        if not d:
            return None
        diff = lambda xs: sum(x - y for x, y in xs) / len(xs)
        lo, hi = boot(d, diff)
        return {"n_tasks": len(d), "point": round(diff(d), 3), "ci95": [round(lo, 3), round(hi, 3)]}

    res["contrasts"] = {"P-O": contrast("P", "O"), "P-N": contrast("P", "N"), "O-N": contrast("O", "N")}
    po = res["contrasts"]["P-O"]
    res["q1"] = {"o_better": po["ci95"][1] < 0, "pi_noninferior": po["ci95"][0] >= -0.10}
    res["brief_effect_claimed"] = res["contrasts"]["P-N"]["ci95"][0] > 0 and res["contrasts"]["O-N"]["ci95"][0] > 0
    res["q2_exploratory_P-O"] = {ti: contrast("P", "O", {ti}) for ti in TIERS}
    res["q2_exploratory_P-O"]["easy-moderate+moderate"] = contrast("P", "O", {"easy-moderate", "moderate"})
    wt = {}
    for key in ("total_tokens", "uncached_tokens", "secs", "tools", "requests"):
        pairs = [(recs[r, "P", t][key], recs[r, "O", t][key]) for r in reps for t in tids
                 if (r, "P", t) in recs and (r, "O", t) in recs and recs[r, "P", t][key] is not None and recs[r, "O", t][key] is not None]
        if pairs:
            wt[key] = {"median_P": S.median(a for a, _ in pairs), "median_O": S.median(b for _, b in pairs),
                       "ratio": round(S.median(a for a, _ in pairs) / S.median(b for _, b in pairs), 3)}
    res["weight_descriptive"] = wt
    res["brief_validity"] = {a: sum(1 for (r, ar, t), v in recs.items() if ar == a and v["valid"]) for a in ("P", "O")}
    return res


def main():
    got = analyze()
    saved = json.loads((BASE / "analysis.json").read_text(encoding="utf-8"))
    assert json.loads(json.dumps(got)) == saved, "recomputed analysis differs from saved analysis.json"
    print(f"matches saved analysis ({got['n_tasks']} tasks x {len(got['repeats'])} repeats; successes {got['successes']}; Q1 {got['q1']})")


if __name__ == "__main__":
    main()