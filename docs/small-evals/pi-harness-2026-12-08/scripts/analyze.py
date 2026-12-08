"""Offline reanalysis of the pi harness studies from the reduced rows; Python 3 standard library only, no inference.

Adapted from the private drivers' analyze() functions (same percentile bootstrap, 10,000 resamples). Run from the package directory:
    python -B scripts/analyze.py            # recompute all four analyses and compare with the saved analysis.json files
Saved analysis.json is never modified.
"""
import json
import random
import statistics as S
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
STUDIES = {  # name: (kind, bootstrap seed)
    "brief-t66h": ("brief", 6608), "implementer-t66h": ("impl", 6609), "brief-fresh-1": ("brief", 7102), "brief-fresh-2": ("brief", 7102)}


def lines(path):
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()]


def boot(vals, stat, seed, n=10000):
    rng = random.Random(seed)
    k = len(vals)
    draws = sorted(stat([vals[rng.randrange(k)] for _ in range(k)]) for _ in range(n))
    return draws[int(0.025 * n)], draws[int(0.975 * n) - 1]


def ratio(xs):
    den = S.median(b for _, b in xs)
    return S.median(a for a, _ in xs) / den if den else float("nan")


def analyze_brief(d, seed):
    recs = {(r["arm"], r["task_id"]): r for r in lines(d / "brief-steps.jsonl")}
    rows = {(r["study_arm"], r["task_id"]): r for r in lines(d / "rows.jsonl")}
    tids = sorted({t for _, t in rows if ("O", t) in rows and ("P", t) in rows and ("O", t) in recs and ("P", t) in recs})
    res = {"n_pairs": len(tids)}
    pairs_q = [(int(bool(rows["P", t]["success"])), int(bool(rows["O", t]["success"]))) for t in tids]
    res["successes"] = {"P": sum(a for a, _ in pairs_q), "O": sum(b for _, b in pairs_q)}
    res["discordant"] = {"P_only": sum(1 for a, b in pairs_q if a and not b), "O_only": sum(1 for a, b in pairs_q if b and not a)}
    diff = lambda xs: sum(a - b for a, b in xs) / len(xs)
    lo, hi = boot(pairs_q, diff, seed)
    res["quality"] = {"P_minus_O": round(diff(pairs_q), 3), "ci95": [round(lo, 3), round(hi, 3)], "non_inferior": lo > -0.15}
    wt = {}
    for key in ("total_tokens", "uncached_tokens", "secs", "first_prompt_tokens", "tools", "steps", "requests"):
        pairs = [(recs["P", t][key], recs["O", t][key]) for t in tids if recs["P", t][key] is not None and recs["O", t][key] is not None]
        if not pairs:
            continue
        r_lo, r_hi = boot(pairs, ratio, seed)
        wt[key] = {"median_P": S.median(a for a, _ in pairs), "median_O": S.median(b for _, b in pairs),
                   "ratio": round(ratio(pairs), 3), "ci95": [round(r_lo, 3), round(r_hi, 3)]}
    res["weight"] = wt
    res["brief_validity"] = {a: sum(1 for t in tids if recs[a, t]["valid"]) for a in ("O", "P")}
    lighter = all(k in wt and wt[k]["ratio"] <= 0.75 and wt[k]["ci95"][1] < 1 for k in ("total_tokens", "secs"))
    res["pi_lighter"] = lighter
    res["switch_to_pi"] = bool(lighter and res["quality"]["non_inferior"])
    return res


def analyze_impl(d, seed):
    rows = {(r["study_arm"], r["task_id"]): r for r in lines(d / "rows.jsonl")}
    tids = sorted({t for _, t in rows if ("S", t) in rows and ("P", t) in rows})
    pairs_q = [(int(bool(rows["P", t]["success"])), int(bool(rows["S", t]["success"]))) for t in tids]
    diff = lambda xs: sum(a - b for a, b in xs) / len(xs)
    lo, hi = boot(pairs_q, diff, seed)
    res = {"n_pairs": len(tids), "successes": {"P": sum(a for a, _ in pairs_q), "S": sum(b for _, b in pairs_q)},
           "discordant": {"P_only": sum(1 for a, b in pairs_q if a and not b), "S_only": sum(1 for a, b in pairs_q if b and not a)},
           "quality": {"P_minus_S": round(diff(pairs_q), 3), "ci95": [round(lo, 3), round(hi, 3)], "non_inferior": lo > -0.15}, "weight": {}}
    for key in ("total_tokens", "uncached_tokens", "task_seconds", "requests"):
        pairs = [(rows["P", t][key], rows["S", t][key]) for t in tids if rows["P", t].get(key) is not None and rows["S", t].get(key) is not None]
        if not pairs:
            continue
        r_lo, r_hi = boot(pairs, ratio, seed)
        res["weight"][key] = {"median_P": S.median(a for a, _ in pairs), "median_S": S.median(b for _, b in pairs),
                              "ratio": round(ratio(pairs), 3), "ci95": [round(r_lo, 3), round(r_hi, 3)]}
    w = res["weight"]
    res["pi_lighter"] = all(k in w and w[k]["ratio"] <= 0.75 and w[k]["ci95"][1] < 1 for k in ("total_tokens", "task_seconds"))
    res["replace_patchsmith"] = bool(res["pi_lighter"] and res["quality"]["non_inferior"])
    return res


def main():
    for name, (kind, seed) in STUDIES.items():
        d = BASE / name
        got = (analyze_brief if kind == "brief" else analyze_impl)(d, seed)
        saved = json.loads((d / "analysis.json").read_text(encoding="utf-8"))
        assert json.loads(json.dumps(got)) == saved, f"{name}: recomputed analysis differs from saved analysis.json"
        print(f"{name}: matches saved analysis ({got['n_pairs']} pairs, successes {got['successes']})")


if __name__ == "__main__":
    main()
