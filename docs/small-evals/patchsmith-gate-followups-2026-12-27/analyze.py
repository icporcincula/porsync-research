"""Frozen analysis. python -B analyze.py a|b|c   Needs ids, statuses, counts and pass flags only."""
import importlib.util
import json
import random
import sys
from pathlib import Path

R = Path(__file__).resolve().parent
L = lambda p: [json.loads(x) for x in open(p, encoding="utf8") if x.strip()]


def boot(groups, n=10000, seed=1226):
    """groups: list of lists of differences. A: one mean per task. C uses the benchmark's own code."""
    d = [sum(g) / len(g) for g in groups]
    rng = random.Random(seed)
    b = sorted(sum(rng.choices(d, k=len(d))) / len(d) for _ in range(n))
    return dict(mean=round(sum(d) / len(d), 4), low=round(b[int(.025 * n)], 4), high=round(b[int(.975 * n) - 1], 4), tasks=len(d),
                lower=sum(x < 0 for x in d), equal=sum(x == 0 for x in d), higher=sum(x > 0 for x in d))


ok = lambda r: bool(r["accepted"])
good = lambda r: bool(r["accepted"] and r["s"]["passed"])
wrong = lambda r: bool(r["accepted"] and not r["s"]["passed"])


def load(part):
    s = {x["unit"]: x for x in L(R / f"scores-{part}.jsonl")}
    rows = [r | {"s": s[r["unit"]]} for r in L(R / f"attempts-{part}.jsonl")]
    assert len(rows) == len(s) == len(json.load(open(R / "schedule.json"))[part])
    return rows


def arm(x):
    n, c, w = sum(map(ok, x)), sum(map(good, x)), sum(map(wrong, x))
    why = {}
    for r in x:
        k = "accepted" if ok(r) else f"{r['status']}:{r['reason']}"
        why[k] = why.get(k, 0) + 1
    sec = sum(r.get("patchsmith_seconds") or 0 for r in x)
    return dict(runs=len(x), accepted=n, correct=c, wrong=w, precision=round(c / n, 4) if n else None, outcomes=dict(sorted(why.items())),
                patchsmith_seconds_mean=round(sec / len(x), 2), pi_seconds_mean=round(sum(r.get("pi_seconds") or 0 for r in x) / len(x), 2),
                turns_mean=round(sum(r.get("turns") or 0 for r in x) / len(x), 2), tokens_est=sum(r.get("tokens_est") or 0 for r in x),
                infrastructure_reruns=sum(r["infrastructure_reruns"] for r in x))


def retries(x):
    """Exact attribution inside the recovery arm: checks[0] is what recovery off would have withheld."""
    t = [r for r in x if r.get("recovery")]
    first = [r["s"]["checks"][0] for r in t]
    base = [r for r in x if not r.get("recovery")]
    extra = lambda k: round(sum(r[k] or 0 for r in t) / len(t), 2) if t else None
    return dict(retried=len(t), feedback_from_check=sum(r["recovery"]["check_failed"] for r in t), feedback_from_suite=sum(r["recovery"]["suite_failed"] for r in t),
                edited_after_feedback=sum(r["recovery"]["writes_after"] > 0 for r in t), released=sum(map(ok, t)), rescued_correct=sum(map(good, t)),
                released_wrong=sum(map(wrong, t)), still_withheld=len(t) - sum(map(ok, t)), first_candidate_already_correct=sum(c["passed"] for c in first),
                same_run_without_retry=dict(accepted=sum(map(ok, base)), correct=sum(map(good, base)), wrong=sum(map(wrong, base))),
                turns_after_feedback_mean=round(sum(r["recovery"]["turns_after"] for r in t) / len(t), 2) if t else None,
                seconds_mean_retried=extra("patchsmith_seconds"), seconds_mean_not_retried=round(sum(r.get("patchsmith_seconds") or 0 for r in base) / max(1, len(base)), 2))


def diffs(rows, key, f, hi, lo, field, tasks=None):
    pairs = {}
    for r in rows:
        if r.get("pair") is not None:
            pairs.setdefault((r["task"], r["pair"]), {})[r[field]] = r
    out = {}
    for (t, _), p in pairs.items():
        if tasks is None or t in tasks:
            out.setdefault(t, []).append(f(p[hi]) - f(p[lo]))
    return boot([out[t] for t in sorted(out)])


def part_a():
    rows = load("a")
    by = {m: [r for r in rows if r["mode"] == m] for m in ("gate", "recovery")}
    c, w = (diffs(rows, None, f, "recovery", "gate", "mode") for f in (good, wrong))
    prior = set(json.load(open("prior-topics.json")))
    fresh = {r["task"] for r in rows} - prior
    pairs = {}
    for r in rows:
        pairs.setdefault(r["pair"], {})[r["mode"]] = r
    return dict(arms={m: arm(x) for m, x in by.items()}, retries=retries(by["recovery"]), correct=c, wrong=w,
                label="rescues_without_material_extra_wrong" if c["low"] > 0 and w["high"] < .10 else "rescues_with_possible_extra_wrong" if c["low"] > 0
                else "more_wrong_only" if w["low"] > 0 else "not_shown",
                without_prior_topics=dict(correct=diffs(rows, None, good, "recovery", "gate", "mode", fresh), wrong=diffs(rows, None, wrong, "recovery", "gate", "mode", fresh)),
                pairs=len(pairs), pairs_identical_accepted_patch=sum(ok(p["gate"]) and p["gate"].get("patch_sha256") == p["recovery"].get("patch_sha256") for p in pairs.values()),
                withheld_with_recovery_off=dict(total=sum(r["reason"] == "unverified" for r in by["gate"]),
                                                candidate_was_correct=sum(bool(r["s"]["checks"] and r["s"]["checks"][-1]["passed"]) for r in by["gate"] if r["reason"] == "unverified")))


def part_b():
    rows = load("b")
    has = lambda r: r["brief_words"] is not None
    res = {}
    for s in ("affected", "other"):
        x = [r for r in rows if r["stratum"] == s]
        tasks = {r["task"] for r in x}
        res[s] = {p: dict(arm([r for r in x if r["policy"] == p]), usable_briefs=sum(has(r) for r in x if r["policy"] == p),
                          second_try=sum(bool(r["rejected_words"]) for r in x if r["policy"] == p),
                          rejected_words=[r["rejected_words"] for r in x if r["policy"] == p and r["rejected_words"]],
                          brief_words=sorted(r["brief_words"] for r in x if r["policy"] == p and has(r))) for p in ("current", "counted")}
        res[s]["counted_minus_current"] = {n: diffs(rows, None, f, "counted", "current", "policy", tasks) for n, f in (("usable", has), ("correct", good), ("wrong", wrong))}
    saved = [r for r in rows if r["policy"] == "saved_overlong"]
    d = res["affected"]["counted_minus_current"]["usable"]
    return dict(res, saved_overlong=arm(saved), label="works" if d["low"] > 0 else "not_shown")


def part_c():
    rows = [r for r in load("c") if r["mode"] != "brief"]
    briefs = [r for r in L(R / "attempts-c.jsonl") if r["mode"] == "brief"]
    dropped = sorted({r["case"] for r in rows if r["status"] == "infrastructure"})
    rows = [r for r in rows if r["case"] not in dropped]
    seen = lambda r: r["s"]["passed"] if ok(r) else bool(r["s"]["checks"] and r["s"]["checks"][-1]["passed"])
    flat = [dict(case=r["case"], mode=r["mode"], state="completed", returned=ok(r), returned_hidden=good(r), candidate_hidden=seen(r)) for r in rows]
    spec = importlib.util.spec_from_file_location("frozen", R / "x/tmp/ps-trusted-recovery/bench-v1/analyze.py")
    frozen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(frozen)
    ids = [r["case"] for r in briefs if r["case"] not in dropped]
    if dropped:  # same code, reduced complete-case set
        src = Path(spec.origin).read_text("utf8").replace("len(rows) != 150", f"len(rows) != {3 * len(ids)}")
        exec(compile(src.split('if __name__')[0], "reduced", "exec"), frozen.__dict__)
    by = {m: [r for r in rows if r["mode"] == m] for m in ("stock", "gate", "recovery")}
    st = [r for r in by["stock"] if ok(r)]
    return dict(cases=len(ids), dropped=dropped, briefs={k: sum(r["brief_source"] == k for r in briefs) for k in ("delivered", "overlong_draft", "none")},
                brief_seconds_mean=round(sum(r["pi_seconds"] for r in briefs) / len(briefs), 1), arms={m: arm(x) for m, x in by.items()},
                retries=retries(by["recovery"]), frozen_analysis=frozen.analyze(flat, ids),
                same_patch_check_on_stock=dict(wrong_blocked=sum(not good(r) and not r["s"]["detail"]["reproducer"] for r in st), wrong_kept=sum(not good(r) and r["s"]["detail"]["reproducer"] for r in st),
                                               correct_blocked=sum(good(r) and not r["s"]["detail"]["reproducer"] for r in st), correct_kept=sum(good(r) and r["s"]["detail"]["reproducer"] for r in st)),
                withheld_by_gate=dict(total=sum(r["reason"] == "unverified" for r in by["gate"]), candidate_was_correct=sum(seen(r) for r in by["gate"] if r["reason"] == "unverified")),
                cases_correct_in_any_mode=len({r["case"] for r in rows if good(r)}))


if __name__ == "__main__":
    out = dict(a=part_a, b=part_b, c=part_c)[sys.argv[1]]()
    (R / f"results-{sys.argv[1]}.json").write_text(json.dumps(out, indent=1) + "\n", "utf8")
    print(json.dumps(out, indent=1))
