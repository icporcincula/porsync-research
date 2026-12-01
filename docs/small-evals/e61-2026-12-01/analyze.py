"""E61 accounting from the reduced public rows (no model calls). Writes summary.json next to this file.
Stage A: stall and acceptance per arm on the 11 development tasks. Stage B: pre-registered decision rule from amendment 2."""
import json
import random
from pathlib import Path

here = Path(__file__).resolve().parent
SEED, N = 6161, 10000
PRIMARY = ("new_script", "scorer_summary_repair")
STALL = ("truncation", "empty_turn")


def load(name):
    return [json.loads(x) for x in (here / name).read_text(encoding="utf-8").splitlines() if x.strip()]


def per_task(rows, key, f):
    by = {}
    for r in rows:
        by.setdefault(r[key], []).append(f(r))
    return {k: sum(v) / len(v) for k, v in by.items()}


def boot(b, c):
    keys = sorted(set(b) & set(c))
    d = [b[k] - c[k] for k in keys]
    rnd = random.Random(SEED)
    m = sorted(sum(rnd.choice(d) for _ in d) / len(d) for _ in range(N))
    return [sum(d) / len(d), m[int(0.025 * N)], m[int(0.975 * N) - 1]]


def stage_a():
    rows = load("rows-stage-a.jsonl")
    out = {}
    for arm in "CB":
        rs = [r for r in rows if r["arm"] == arm]
        out[arm] = {"attempts": len(rs), "stall": sum(bool(r["stall"]) for r in rs),
                    "accepted": sum(r["verdict"] == "accepted" for r in rs)}
    sa = lambda arm: per_task([r for r in rows if r["arm"] == arm], "task", lambda r: float(bool(r["stall"])))  # noqa: E731
    out["stall_diff_B_minus_C"] = boot(sa("B"), sa("C"))
    return out


def stage_b():
    rows = load("rows-stage-b.jsonl")
    c = [r for r in rows if r["arm"] == "C"]
    b = [r for r in rows if r["arm"] == "B"]
    stall = lambda r: r["failure_code"] in STALL  # noqa: E731
    ok = lambda r: bool(r["success"])  # noqa: E731
    cp = [r for r in c if r["family"] in PRIMARY]
    bp = [r for r in b if r["family"] in PRIMARY]
    out = {"attempts": {"C": len(c), "B": len(b)}, "success": {"C": sum(map(ok, c)), "B": sum(map(ok, b))},
           "stall_all_families": {"C": sum(map(stall, c)), "B": sum(map(stall, b))},
           "primary_stalls": {"C": sum(map(stall, cp)), "B": sum(map(stall, bp))},
           "primary_stall_diff_B_minus_C": boot(per_task(bp, "task_id", stall), per_task(cp, "task_id", stall)),
           "primary_success_diff_B_minus_C": boot(per_task(bp, "task_id", ok), per_task(cp, "task_id", ok)),
           "failure_codes": {}, "family_success": {}}
    for arm, rs in (("C", c), ("B", b)):
        for r in rs:
            out["failure_codes"].setdefault(arm, {})
            out["failure_codes"][arm][r["failure_code"]] = out["failure_codes"][arm].get(r["failure_code"], 0) + 1
    for fam in sorted({r["family"] for r in rows}):
        out["family_success"][fam] = {a: sum(ok(r) for r in rs if r["family"] == fam) for a, rs in (("C", c), ("B", b))}
    d_all = out["success"]["B"] / len(b) - out["success"]["C"] / len(c)
    ctrl_drop = any(v["C"] - v["B"] >= 4 for f, v in out["family_success"].items() if f not in PRIMARY)  # 2 tasks x 2 repeats
    if d_all < -0.05 or ctrl_drop:
        out["decision"] = "regression"
    elif out["primary_stalls"]["C"] < 6:
        out["decision"] = "inconclusive_low_baseline"
    elif out["primary_stalls"]["B"] <= out["primary_stalls"]["C"] / 2 and d_all >= -0.025:
        out["decision"] = "confirmed" if out["primary_stall_diff_B_minus_C"][2] < 0 else "consistent"
    else:
        out["decision"] = "no_effect"
    return out


summary = {"stage_a": stage_a(), "stage_b": stage_b()}
(here / "summary.json").write_text(json.dumps(summary, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"stage_b_decision": summary["stage_b"]["decision"], "stage_a": summary["stage_a"]}))
