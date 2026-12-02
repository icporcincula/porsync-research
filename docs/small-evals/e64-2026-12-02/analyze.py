"""Offline arithmetic check of released pass/fail tables; no inference or private inputs."""
import json
from pathlib import Path
root = Path(__file__).resolve().parent
rounds = []
for number, suffix in enumerate(("", "b", "c"), 1):
    text = (root / f"e64-heldout6{suffix}-results-2026-12-02.md").read_text(encoding="utf-8")
    patterns = [[c.strip() for c in line.split("|")[2:5]] for line in text.splitlines() if line.startswith("| h-")]
    assert len(patterns) == 6
    assert all(len(p) == 5 and set(p) <= {"P", "F"} for row in patterns for p in row)
    counts = [sum(row[a][3:].count("P") for row in patterns) for a in range(3)]
    expected = ((1, 2, 9), (0, 9, 7), (0, 11, 10))[number - 1]
    assert tuple(counts) == expected
    rounds.append(dict(round=number, follow_on_denominator_per_arm=12, none=counts[0], online=counts[1], consolidated=counts[2], difference=counts[2]-counts[1], decision=("promising_underpowered", "consolidation_hurts", "no_detectable_benefit")[number-1]))
result = dict(rounds=rounds, difference_sum= sum(r["difference"] for r in rounds), denominator_per_arm=36, interpretation="Mixed local result; no replicated benefit. Sum is descriptive across design variants, not confirmation.")
actual = json.dumps(result, indent=2) + "\n"
assert actual == (root / "analysis-summary.json").read_text(encoding="utf-8")
print(actual, end="")
