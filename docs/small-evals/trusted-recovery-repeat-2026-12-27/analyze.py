"""Frozen analysis for the later 150-attempt run: analyze.py <results.jsonl>.

One row per (case, mode) with state, returned, candidate_hidden and, if returned, returned_hidden.
Refuses anything but a complete schedule. `--selftest` exercises it on made-up rows.
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODES = ("stock", "gate", "recovery")
PAIRS = (("gate", "stock"), ("recovery", "gate"), ("recovery", "stock"))
OUTCOMES = {
    "false_completion": lambda r: bool(r["returned"] and not r["returned_hidden"]),
    "correct_return": lambda r: bool(r["returned"] and r["returned_hidden"]),
    "candidate_correct": lambda r: bool(r["candidate_hidden"]),
}
DRAWS, SEED = 10000, 20261226


def analyze(rows, ids):
    cells = {(r["case"], r["mode"]): r for r in rows}
    if len(rows) != 150 or set(cells) != {(i, m) for i in ids for m in MODES}:
        raise ValueError("incomplete or duplicated schedule")
    if any(r["state"] != "completed" for r in rows):
        raise ValueError("infrastructure rows are not outcomes")
    repos = {}
    for ident in ids:
        repos.setdefault(ident.split("#")[0], []).append(ident)
    names = sorted(repos)
    report = {"counts": {m: {o: sum(f(cells[i, m]) for i in ids) for o, f in OUTCOMES.items()} for m in MODES}}
    for new, base in PAIRS:
        for outcome, f in OUTCOMES.items():
            delta = {i: f(cells[i, new]) - f(cells[i, base]) for i in ids}
            rng = random.Random(SEED)
            draws = []
            for _ in range(DRAWS):
                picked = [i for name in rng.choices(names, k=len(names)) for i in repos[name]]
                draws.append(sum(delta[i] for i in picked) / len(picked))
            draws.sort()
            report[f"{new}-{base}:{outcome}"] = dict(
                difference=sum(delta.values()) / len(ids),
                ci95=[draws[int(0.025 * DRAWS)], draws[int(0.975 * DRAWS) - 1]],
                gained=sum(d > 0 for d in delta.values()), lost=sum(d < 0 for d in delta.values()))
    return report


def selftest(ids):
    rows = [dict(case=i, mode=m, state="completed", returned=m != "gate", candidate_hidden=m == "recovery",
                 returned_hidden=m == "recovery") for i in ids for m in MODES]
    report = analyze(rows, ids)
    assert report["gate-stock:false_completion"]["ci95"] == [-1.0, -1.0]
    assert report["recovery-gate:correct_return"]["difference"] == 1.0
    for broken in (rows[:-1], rows[:-1] + [rows[0]], rows[:-1] + [{**rows[-1], "state": "infrastructure"}]):
        try:
            analyze(broken, ids)
        except ValueError:
            continue
        raise AssertionError("accepted a broken schedule")
    print("analysis selftest passed (made-up rows, no results)")


if __name__ == "__main__":
    case_ids = [c["id"] for c in json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))["cases"]]
    if sys.argv[1] == "--selftest":
        selftest(case_ids)
    else:
        lines = Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
        print(json.dumps(analyze([json.loads(x) for x in lines], case_ids), indent=1))
