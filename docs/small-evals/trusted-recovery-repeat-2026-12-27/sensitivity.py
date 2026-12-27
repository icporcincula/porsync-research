"""Post-hoc sensitivity, written after outcomes were known. Not part of the frozen analysis.

Drops named cases and repeats the frozen repository bootstrap: sensitivity.py [folder].
"""
import json, random, sys
from pathlib import Path

import analyze

# Case positions: 17 and 18 have the known grade mismatches; 18 was also resampled after the
# exit-137 stop; 30 was recorded by hand after the controller terminated.
DROPS = {"none": [], "grade_mismatch_cases": [17, 18], "resampled_case": [18],
         "hand_recorded_case": [30], "all_three_cases": [17, 18, 30]}


def paired(cells, ids, new, base, outcome):
    f = analyze.OUTCOMES[outcome]
    delta = {i: f(cells[i, new]) - f(cells[i, base]) for i in ids}
    repos = {}
    for i in ids:
        repos.setdefault(i.split("#")[0], []).append(i)
    names, rng, draws = sorted(repos), random.Random(analyze.SEED), []
    for _ in range(analyze.DRAWS):
        picked = [i for n in rng.choices(names, k=len(names)) for i in repos[n]]
        draws.append(sum(delta[i] for i in picked) / len(picked))
    draws.sort()
    return {"difference": sum(delta.values()) / len(ids),
            "ci95": [draws[int(.025 * analyze.DRAWS)], draws[int(.975 * analyze.DRAWS) - 1]],
            "gained": sum(d > 0 for d in delta.values()), "lost": sum(d < 0 for d in delta.values())}


def build(rows, ids):
    cells = {(r["case"], r["mode"]): r for r in rows}
    report = {"post_hoc": True, "dropped_case_positions": DROPS, "analyses": {}}
    for name, drop in DROPS.items():
        keep = [i for n, i in enumerate(ids) if n not in drop]
        report["analyses"][name] = {"cases": len(keep)} | {
            f"{a}-{b}:{o}": paired(cells, keep, a, b, o)
            for a, b in analyze.PAIRS for o in ("false_completion", "correct_return")}
    triggered = [r for r in rows if r["mode"] == "recovery" and r["recovered"]]
    report["recovery_triggered"] = {
        "attempts": len(triggered),
        "returned_pass": sum(bool(r["returned"] and r["returned_hidden"]) for r in triggered),
        "returned_fail": sum(bool(r["returned"] and not r["returned_hidden"]) for r in triggered),
        "not_returned": sum(not r["returned"] for r in triggered)}
    return report


if __name__ == "__main__":
    here = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent)
    rows = [json.loads(x) for x in (here / "results.jsonl").read_text("utf8").splitlines()]
    ids = [c["id"] for c in json.loads((here / "manifest.json").read_text("utf8"))["cases"]]
    report = build(rows, ids)
    frozen = json.loads((here / "analysis.json").read_text("utf8"))
    for key, value in report["analyses"]["none"].items():
        if key != "cases":
            assert value == frozen[key], key
    (here / "sensitivity.json").write_bytes((json.dumps(report, indent=2) + "\n").encode())
    print(json.dumps(report, indent=1))
