"""Recompute descriptive results offline with Python 3."""

import json
import random
import statistics as st
from pathlib import Path

root = Path(__file__).parent
rows = json.loads((root / "retry.json").read_bytes())
assert len(rows) == 93 and {(r["task"], r["seed"]) for r in rows} == {
    (t, s) for t in range(1, 32) for s in range(3)
}
assert all(r["passed"] in (0, 1) for r in rows)
scores = [sum(r["passed"] for r in rows if r["task"] == t) for t in range(1, 32)]
rng = random.Random(1215)
boot = sorted(sum(rng.choices(scores, k=31)) / 93 for _ in range(10000))
print(
    "Seed passes", [sum(r["passed"] for r in rows if r["seed"] == s) for s in range(3)]
)
print(
    "Resolution",
    sum(scores) / 93,
    "task bootstrap",
    boot[249],
    boot[9749],
    "tasks by successes",
    [scores.count(k) for k in range(4)],
)
print("Timeouts", sum(r["timeout"] for r in rows))
for key in ["seconds", "inputs", "outputs", "turns"]:
    values = [r[key] for r in rows if r[key] is not None]
    print(key, len(values), sum(values), st.median(values) if values else None)

pairs = json.loads((root / "router.json").read_bytes())["pairs"]
assert len(pairs) == 106 and {r["index"] for r in pairs} == set(range(106))
for arm in ("on", "off"):
    base = [r for r in pairs if r[arm + "_base"]]
    print(arm, len(base), sum(r[arm + "_extended"] for r in base))
