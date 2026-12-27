"""Frozen analysis. python -B analyze.py attempts.jsonl scores.jsonl manifest.json prior-topics.json OUT.json
Needs only ids, statuses and counts; no task content."""
import json
import random
import sys


def lines(p):
    return [json.loads(x) for x in open(p, encoding="utf8") if x.strip()]


def boot(d, seed=1222, n=10000):
    rng = random.Random(seed)
    b = sorted(sum(rng.choices(d, k=len(d))) / len(d) for _ in range(n))
    return dict(mean=round(sum(d) / len(d), 4), low=round(b[int(.025 * n)], 4), high=round(b[int(.975 * n) - 1], 4),
                tasks_lower=sum(x < 0 for x in d), tasks_equal=sum(x == 0 for x in d), tasks_higher=sum(x > 0 for x in d))


def main(attempts, scores, manifest, prior, out):
    m = json.load(open(manifest, encoding="utf8"))
    score = {s["unit"]: s for s in lines(scores)}
    rows = {(r["task"], r["repeat"], r["arm"]): r | {"score": score[r["unit"]]} for r in lines(attempts)}
    tasks, reps, arms = [t["id"] for t in m["tasks"]], range(1, m["repeats"] + 1), m["arms"]
    assert set(rows) == {(t, r, a) for t in tasks for r in reps for a in arms} and len(score) == len(rows) == 240
    good = lambda r: r["score"]["passed"]                       # accepted and hidden-correct
    false = lambda r: r["accepted"] and not r["score"]["passed"]  # accepted but wrong
    ok = lambda r: r["accepted"]
    diff = lambda f, ts: [sum(f(rows[t, r, "gate_on"]) - f(rows[t, r, "gate_off"]) for r in reps) / len(reps) for t in ts]
    res = dict(manifest=m["sha256"], arms={})
    for a in arms:
        x = [r for r in rows.values() if r["arm"] == a]
        n, c, w = sum(map(ok, x)), sum(map(good, x)), sum(map(false, x))
        reasons = {}
        for r in x:
            k = "accepted" if ok(r) else f"{r['status']}:{r['reason']}"
            reasons[k] = reasons.get(k, 0) + 1
        sec, s = [r["seconds"] for r in x], sorted(r["seconds"] for r in x)
        res["arms"][a] = dict(
            runs=len(x), accepted=n, correct=c, false_accepted=w, coverage=round(n / len(x), 4), precision=round(c / n, 4) if n else None,
            correct_by_repeat=[sum(good(rows[t, r, a]) for t in tasks) for r in reps],
            false_by_repeat=[sum(false(rows[t, r, a]) for t in tasks) for r in reps],
            tasks_correct_in_all_repeats=sum(all(good(rows[t, r, a]) for r in reps) for t in tasks),
            tasks_correct_in_no_repeat=sum(not any(good(rows[t, r, a]) for r in reps) for t in tasks),
            outcomes=dict(sorted(reasons.items())), seconds_total=round(sum(sec), 1), seconds_mean=round(sum(sec) / len(x), 2),
            seconds_median=round((s[59] + s[60]) / 2, 2), seconds_per_correct=round(sum(sec) / c, 1) if c else None,
            pi_seconds_total=round(sum(r["pi_seconds"] for r in x), 1), patchsmith_seconds_total=round(sum(r.get("patchsmith_seconds") or 0 for r in x), 1),
            patchsmith_turns=sum(r.get("turns") or 0 for r in x), patchsmith_tokens_est=sum(r.get("tokens_est") or 0 for r in x),
            pi_tokens={k: sum(r["pi"][k] for r in x) for k in ("input", "output", "cache_read")},
            infrastructure_reruns=sum(r["infrastructure_reruns"] for r in x))
    on = [r for r in rows.values() if r["arm"] == "gate_on" and r.get("gate")]
    res["gate_on_final_checks"] = dict(
        baseline_reproduced=sum(r["gate"]["baseline_exit"] == 1 for r in on), reached_final_check=sum(r["gate"]["issue_exit"] is not None for r in on),
        passed_both=sum(r["gate"]["issue_exit"] == 0 and r["gate"]["tests_exit"] == 0 for r in on),
        issue_check_failed=sum(r["gate"]["issue_exit"] == 1 for r in on),
        suite_only_failed=sum(r["gate"]["issue_exit"] == 0 and r["gate"]["tests_exit"] == 1 for r in on),
        accepted_but_fresh_clone_check_failed=sum(r["accepted"] and not r["score"]["recheck"]["gate"] for r in on))
    off = [r for r in rows.values() if r["arm"] == "gate_off" and r["accepted"]]
    table = {f"{'correct' if g else 'wrong'}_{'kept' if k else 'blocked'}": sum(good(r) == g and r["score"]["recheck"]["gate"] == k for r in off)
             for g in (True, False) for k in (True, False)}
    res["same_patch_gate_on_off_arm"] = table
    fa, co = boot(diff(false, tasks)), boot(diff(good, tasks))
    res["primary"] = dict(false_accepted_on_minus_off=fa, correct_on_minus_off=co)
    res["coverage_on_minus_off"] = boot(diff(ok, tasks))
    res["decision"] = ("fewer_false_acceptances_without_material_loss" if fa["high"] < 0 and co["low"] > -.10 else
                       "fewer_false_acceptances_possible_lost_fixes" if fa["high"] < 0 else
                       "more_false_acceptances" if fa["low"] > 0 else "not_shown")
    seen = set(json.load(open(prior, encoding="utf8")))
    fresh = [t for t in tasks if t not in seen]
    res["sensitivity_without_prior_topics"] = dict(tasks=len(fresh), false_accepted=boot(diff(false, fresh)), correct=boot(diff(good, fresh)))
    json.dump(res, open(out, "w", encoding="utf8"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
