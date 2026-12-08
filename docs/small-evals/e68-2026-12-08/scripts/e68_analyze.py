"""E68 frozen analysis: task-clustered paired bootstrap on per-task success (10,000 resamples).
Phase 2: B-A, B-C, C-A (final success, seed 6606). Phase 3: D-D0, D0-A, D-B1, D-A (seed 6607).
Lift only if point difference >= +0.15 and lower 95% bound > 0; otherwise inconclusive.
Usage: python -B scripts/e68_analyze.py [phase2_dir] [phase3_dir] (defaults: both packaged phases).
Publication adaptation checks saved summaries against reduced rows before the original bootstrap."""
import json
import random
import sys
from pathlib import Path

base = Path(__file__).resolve().parents[1]
p2 = Path(sys.argv[1]) if len(sys.argv) > 1 else base / "phase2"
p3 = Path(sys.argv[2]) if len(sys.argv) > 2 else (base / "phase3" if len(sys.argv) == 1 else None)


def check_rows(directory, arms):
    summary = json.loads((directory / "summary.json").read_text())
    rows = [json.loads(line) for line in (directory / "rows.jsonl").read_text().splitlines()]
    order = json.loads((directory / "plan.json").read_text())["order"]
    assert len(order) == len(set(order)) == summary["n_tasks"] == 32
    assert set(order) == set(summary["per_task"])
    assert len(rows) == len(arms) * 32
    by_key = {(r["task_id"], r["e68_arm"]): r for r in rows}
    assert len(by_key) == len(rows), "duplicate task/arm"
    assert set(by_key) == {(t, a) for t in order for a in arms}
    for arm in arms:
        assert summary["successes"][arm] == sum(by_key[t, arm]["success"] for t in order)
        for task in order:
            row = by_key[task, arm]
            assert row["repeat"] == 1 and isinstance(row["success"], bool)
            assert row["success"] == summary["per_task"][task][arm]
            assert row["success"] == (row["failure_code"] == "success")
            assert row["success"] == row["hidden_passed"]
    if "B1" in arms:
        verdicts = json.loads((directory / "verdicts.json").read_text())
        assert set(verdicts) == set(order)
        for task in order:
            entry = summary["per_task"][task]
            assert verdicts[task][0] == entry["verdict"] == "PASS"
            assert entry["B2"] is None and entry["B_final"] == entry["B1"]
        assert summary["successes"]["B_final"] == summary["successes"]["B1"]
    return set(order)


tasks = check_rows(p2, ("A", "C", "B1"))
if p3:
    assert check_rows(p3, ("D0", "D")) == tasks



def boot(x, y, seed, n=10000):
    k = len(x)
    d = [a - b for a, b in zip(x, y)]
    rnd = random.Random(seed)
    means = sorted(sum(d[rnd.randrange(k)] for _ in range(k)) / k for _ in range(n))
    point = sum(d) / k
    lo, hi = means[int(0.025 * n)], means[int(0.975 * n) - 1]
    verdict = "lift" if point >= 0.15 and lo > 0 else "inconclusive"
    return {"point": round(point, 4), "lo95": round(lo, 4), "hi95": round(hi, 4), "verdict": verdict}


def vec(per, key):
    return [1.0 if per[t][key] else 0.0 for t in sorted(per)]


res = {}
s2 = json.loads((p2 / "summary.json").read_text())
per2 = s2["per_task"]
res["phase2_successes"] = s2["successes"]
for name, (a, b) in {"B-A": ("B_final", "A"), "B-C": ("B_final", "C"), "C-A": ("C", "A")}.items():
    res["phase2_" + name] = boot(vec(per2, a), vec(per2, b), 6606)
if p3 and (p3 / "summary.json").exists():
    s3 = json.loads((p3 / "summary.json").read_text())
    per3 = s3["per_task"]
    res["phase3_successes"] = s3["successes"]
    v = lambda per, k: vec(per, k)  # noqa: E731
    res["phase3_D-D0"] = boot(v(per3, "D"), v(per3, "D0"), 6607)
    res["phase3_D0-A"] = boot(v(per3, "D0"), v(per2, "A"), 6607)
    res["phase3_D-B1"] = boot(v(per3, "D"), v(per2, "B1"), 6607)
    res["phase3_D-A"] = boot(v(per3, "D"), v(per2, "A"), 6607)
out = (p3 or p2) / "analysis.json"
out.write_text(json.dumps(res, indent=1))
print(json.dumps(res, indent=1))
