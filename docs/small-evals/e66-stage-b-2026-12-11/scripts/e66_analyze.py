"""E66 offline analyzer (development; no model output used).

Input rows (dicts): model, harness ('freehand'|'patchsmith'), task, family, repeat,
success (0/1), wall_s (valid attempt wall time incl. failures), valid (bool, default True).
Primary endpoints per model: success difference (FreeHand - Patchsmith, averaged over repeats
within task) and throughput ratio (successes / total wall time) with a family-clustered
percentile bootstrap. Frozen: 10,000 resamples, seed 6602, margin -0.10, ratio >= 1.15.
"""
import json
import math
import random
import sys

MARGIN = -0.10
RATIO_POINT = 1.15
N_BOOT = 10000
SEED = 6602
HARNESSES = ("freehand", "patchsmith")


def _pct(xs, q):
    xs = sorted(xs)
    if not xs:
        return float("nan")
    k = (len(xs) - 1) * q
    lo, hi = math.floor(k), math.ceil(k)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def _summ(rows):
    """rows of one model -> {family: {harness: [success_sum, time_sum]} and per-task mean successes}."""
    fams = {}
    tasks = {}
    for r in rows:
        if r.get("valid", True) is False:
            continue
        f, h = r["family"], r["harness"]
        tasks.setdefault((f, r["task"]), {}).setdefault(h, []).append(r["success"])
        d = fams.setdefault(f, {x: [0.0, 0.0] for x in HARNESSES})
        d[h][0] += r["success"]
        d[h][1] += r["wall_s"]
    return fams, tasks


def complete(rows, n_tasks, repeats):
    seen = {}
    for r in rows:
        if r.get("valid", True) is False:
            continue
        seen.setdefault((r["task"], r["harness"]), set()).add(r["repeat"])
    tasks = {t for t, _ in seen}
    return len(tasks) == n_tasks and all(
        len(seen.get((t, h), ())) == repeats for t in tasks for h in HARNESSES)


def analyze_model(rows, n_tasks=32, repeats=2, n_boot=N_BOOT, seed=SEED):
    fams, tasks = _summ(rows)
    fam_task_diffs = {}
    for (f, t), by_h in tasks.items():
        if all(h in by_h for h in HARNESSES):
            d = sum(by_h["freehand"]) / len(by_h["freehand"]) - sum(by_h["patchsmith"]) / len(by_h["patchsmith"])
            fam_task_diffs.setdefault(f, []).append(d)
    if not fam_task_diffs:
        return {"verdict": "no_data"}
    names = sorted(fam_task_diffs)
    all_diffs = [d for f in names for d in fam_task_diffs[f]]
    diff_point = sum(all_diffs) / len(all_diffs)
    tot = {h: [sum(fams[f][h][0] for f in names), sum(fams[f][h][1] for f in names)] for h in HARNESSES}

    def ratio(sel):
        s = {h: sum(fams[f][h][0] for f in sel) for h in HARNESSES}
        t = {h: sum(fams[f][h][1] for f in sel) for h in HARNESSES}
        if min(t.values()) <= 0 or s["patchsmith"] == 0:
            return float("nan")
        return (s["freehand"] / t["freehand"]) / (s["patchsmith"] / t["patchsmith"])

    rng = random.Random(seed)
    diffs, ratios = [], []
    for _ in range(n_boot):
        sel = [rng.choice(names) for _ in names]
        ds = [d for f in sel for d in fam_task_diffs[f]]
        diffs.append(sum(ds) / len(ds))
        ratios.append(ratio(sel))
    finite = [x for x in ratios if x == x]
    d_lo, d_hi = _pct(diffs, 0.025), _pct(diffs, 0.975)
    r_point = ratio(names)
    r_lo = _pct(finite, 0.025) if len(finite) > 0.9 * n_boot else float("nan")
    is_complete = complete(rows, n_tasks, repeats)
    if d_hi < MARGIN:
        verdict = "quality_regression"
    elif (is_complete and d_lo > MARGIN and r_point == r_point and r_point >= RATIO_POINT
          and r_lo == r_lo and r_lo > 1.0):
        verdict = "efficiency_candidate"
    else:
        verdict = "inconclusive"
    return {"verdict": verdict, "complete": is_complete, "clusters": len(names),
            "diff_point": diff_point, "diff_ci": [d_lo, d_hi],
            "ratio_point": r_point, "ratio_lo": r_lo,
            "successes": {h: tot[h][0] for h in HARNESSES}, "wall_s": {h: tot[h][1] for h in HARNESSES}}


def analyze(rows, **kw):
    return {m: analyze_model([r for r in rows if r["model"] == m], **kw)
            for m in sorted({r["model"] for r in rows})}


if __name__ == "__main__":
    data = [json.loads(line) for line in open(sys.argv[1], encoding="utf-8") if line.strip()]
    print(json.dumps(analyze(data), indent=1))
