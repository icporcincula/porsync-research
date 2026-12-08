"""Offline reanalysis of the brief quality and REVISE study from the reduced rows; Python 3 standard library only, no inference.

Adapted from the private driver's analyze() function (same task-clustered paired percentile bootstrap, 10,000 resamples, seed 7202).
Run from the package directory:
    python -B scripts/analyze.py     # recompute and compare with the saved analysis.json
Saved analysis.json is never modified.
"""
import json
import random
import statistics as S
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SEED = 7202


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
    reviews = {(r["rep"], r["task_id"]): r for r in lines("review-steps.jsonl")}
    recs = {(r["rep"], r["arm"], r["task_id"]): r for r in lines("brief-steps.jsonl")}
    tids = sorted({t for _, _, t in succ})
    reps = sorted({r for r, _, _ in succ})
    res = {"n_tasks": len(tids), "repeats": reps}
    res["successes"] = {a: sum(v for (r, arm, t), v in succ.items() if arm == a) for a in ("N", "P", "O", "PR")}

    def pr(rep, t):  # PR success: P's row unless the review said REVISE
        rv = reviews.get((rep, t))
        return succ.get((rep, "PR", t)) if rv and rv["verdict"] == "REVISE" else succ.get((rep, "P", t))

    def rate(arm, t):
        vals = [pr(r, t) if arm == "PR" else succ.get((r, arm, t)) for r in reps]
        return None if any(v is None for v in vals) else sum(vals) / len(vals)

    def contrast(a, b):
        d = [(rate(a, t), rate(b, t)) for t in tids if rate(a, t) is not None and rate(b, t) is not None]
        diff = lambda xs: sum(x - y for x, y in xs) / len(xs)
        lo, hi = boot(d, diff)
        return {"n_tasks": len(d), "point": round(diff(d), 3), "ci95": [round(lo, 3), round(hi, 3)]}

    res["contrasts"] = {"P-O": contrast("P", "O"), "P-N": contrast("P", "N"), "O-N": contrast("O", "N"), "PR-P": contrast("PR", "P")}
    q = res["contrasts"]
    po = q["P-O"]
    res["q1"] = "pi_non_inferior" if po["ci95"][0] >= -0.10 else "pi_worse" if po["ci95"][1] < 0 else "inconclusive"
    res["brief_effect_claimed"] = q["P-N"]["ci95"][0] > 0 and q["O-N"]["ci95"][0] > 0
    prp = q["PR-P"]
    res["q2"] = "reviewer_lift" if prp["point"] >= 0.05 and prp["ci95"][0] > 0 else "reviewer_harm" if prp["ci95"][1] < 0 else "inconclusive"
    n_rev = len(reviews)
    revised = [k for k, v in reviews.items() if v["verdict"] == "REVISE"]
    p_failed = [(r, t) for (r, a, t), v in succ.items() if a == "P" and not v]
    flagged_failed = [k for k in p_failed if reviews.get(k, {}).get("verdict") == "REVISE"]
    res["reviewer"] = {"reviews": n_rev, "revise": len(revised), "revise_rate": round(len(revised) / n_rev, 3) if n_rev else None,
                       "p_failed": len(p_failed), "recall_on_failed": round(len(flagged_failed) / len(p_failed), 3) if p_failed else None,
                       "precision": round(sum(1 for k in revised if not succ.get((k[0], "P", k[1]), True)) / len(revised), 3) if revised else None,
                       "no_verdict": sum(1 for v in reviews.values() if v["verdict"] == "NONE")}
    wt = {}
    for key in ("total_tokens", "uncached_tokens", "secs", "tools", "requests"):
        pairs = [(recs[r, "P", t][key], recs[r, "O", t][key]) for r in reps for t in tids
                 if (r, "P", t) in recs and (r, "O", t) in recs and recs[r, "P", t][key] is not None and recs[r, "O", t][key] is not None]
        if pairs:
            wt[key] = {"median_P": S.median(a for a, _ in pairs), "median_O": S.median(b for _, b in pairs),
                       "ratio": round(S.median(a for a, _ in pairs) / S.median(b for _, b in pairs), 3)}
    res["weight_descriptive"] = wt
    res["brief_validity"] = {a: sum(1 for (r, ar, t), v in recs.items() if ar == a and v["valid"]) for a in ("P", "O", "PR")}
    return res


def main():
    got = analyze()
    saved = json.loads((BASE / "analysis.json").read_text(encoding="utf-8"))
    assert json.loads(json.dumps(got)) == saved, "recomputed analysis differs from saved analysis.json"
    print(f"matches saved analysis ({got['n_tasks']} tasks x {len(got['repeats'])} repeats; successes {got['successes']}; Q1 {got['q1']}; Q2 {got['q2']})")


if __name__ == "__main__":
    main()
