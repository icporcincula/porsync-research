"""Recompute the B3 summary from reduced rows only: python analyze.py [rows.json]

Each row: case, index, arm (P native Patchsmith, PA Patchsmith Aider adapter,
A direct Aider CLI), seconds, timeout, returned_change, applied, hidden_pass,
full_pass, passed, outside_hints, touched_tests.
"""
import json
import statistics
import sys
from pathlib import Path

rows = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else "rows.json").read_text(encoding="utf8"))
# Optional post-hoc sensitivity: --exclude a,b,c drops cases (not part of the frozen primary analysis).
if "--exclude" in sys.argv:
    drop = set(sys.argv[sys.argv.index("--exclude") + 1].split(","))
    rows = [r for r in rows if r["case"] not in drop]
    print(f"POST-HOC SENSITIVITY: excluding {sorted(drop)}\n")
ARMS = ["P", "PA", "A"]
NAMES = {"P": "Patchsmith native v5", "PA": "Patchsmith + Aider whole-file adapter", "A": "Direct Aider CLI"}


def ok(r):
    """Primary outcome: frozen protocol counts a timeout as a failure even if its leftover edit passes."""
    return bool(r["passed"]) and not r["timeout"]


def pct(values, q):
    v = sorted(values)
    k = (len(v) - 1) * q
    lo, hi = int(k), min(int(k) + 1, len(v) - 1)
    return v[lo] + (v[hi] - v[lo]) * (k - lo)


cases = sorted({r["case"] for r in rows}, key=lambda c: next(r["index"] for r in rows if r["case"] == c))
by = {(r["case"], r["arm"]): r for r in rows}
assert len(rows) == len(cases) * 3 and all((c, a) in by for c in cases for a in ARMS), "incomplete matrix"

print(f"{len(cases)} cases x 3 arms = {len(rows)} attempts\n")
print("| Arm | Passed | Returned change | Returned but failed | Timeouts | Outside hints | Touched tests | Median s | P90 s |")
print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
summary = {}
for a in ARMS:
    rs = [by[(c, a)] for c in cases]
    secs = [r["seconds"] for r in rs]
    s = dict(passed=sum(ok(r) for r in rs), timeout_edit_would_pass=sum(bool(r["passed"]) and r["timeout"] for r in rs), returned=sum(bool(r["returned_change"]) for r in rs),
             timeouts=sum(bool(r["timeout"]) for r in rs), outside=sum(bool(r.get("outside_hints")) for r in rs),
             tests=sum(bool(r.get("touched_tests")) for r in rs), median=statistics.median(secs), p90=pct(secs, 0.9))
    s["returned_failed"] = s["returned"] - s["passed"]
    summary[a] = s
    print(f"| {NAMES[a]} | {s['passed']}/{len(cases)} | {s['returned']} | {s['returned_failed']} | {s['timeouts']} | "
          f"{s['outside']} | {s['tests']} | {s['median']:.1f} | {s['p90']:.1f} |")

print("\nTimed-out attempts whose leftover edit passes the checks (still failures):",
      {a: summary[a]["timeout_edit_would_pass"] for a in ARMS})
print("\nPairwise case outcomes (row arm passed, column arm failed):")
for a in ARMS:
    print(a, {b: sum(ok(by[(c, a)]) and not ok(by[(c, b)]) for c in cases) for b in ARMS if b != a})
print("\nCases passed by all arms:", sum(all(ok(by[(c, a)]) for a in ARMS) for c in cases),
      "| by none:", sum(not any(ok(by[(c, a)]) for a in ARMS) for c in cases))
print("\n| Case | " + " | ".join(ARMS) + " |\n|---|" + "---|" * len(ARMS))
for c in cases:
    cells = []
    for a in ARMS:
        r = by[(c, a)]
        cells.append("pass" if ok(r) else "timeout" if r["timeout"] else "fail" if r["returned_change"] else "none")
    print(f"| {c} | " + " | ".join(cells) + " |")
