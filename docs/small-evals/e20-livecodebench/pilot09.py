"""Recount the six selected prompts. Run beside pilot09.csv, diag15.csv and ab6.csv."""
import csv
from pathlib import Path

folder = Path(__file__).parent
order = [6, 22, 48, 25, 84, 73]


def load(name, arm=None):
    with (folder / name).open(encoding="utf8") as src:
        selected = [r for r in csv.DictReader(src)
                    if int(r["row"]) in order and r.get("arm") == arm]
    assert sorted(int(r["row"]) for r in selected) == sorted(order)
    return {int(r["row"]): r for r in selected}


pilot = load("pilot09.csv")
for label, rows in [("original", load("diag15.csv", "base")),
                    ("earlier reserve", load("diag15.csv", "high")),
                    ("short budget", load("ab6.csv", "plain")),
                    ("revised", pilot)]:
    for group, expected in [("capped", [22, 25, 73]), ("control", [6, 48, 84])]:
        assert [i for i in order if rows[i]["group"] == group] == expected
        for i in expected:
            assert 0 <= int(rows[i]["passed"]) <= int(rows[i]["code"]) <= 1
        print(label, group, "code", sum(int(rows[i]["code"]) for i in expected),
              "passed", [i for i in expected if int(rows[i]["passed"])])
for key in ("final", "code", "wrap", "passed"):
    print(key, sum(int(r[key]) for r in pilot.values()))
print("Request minutes including initial load", round(sum(float(r["seconds"]) for r in pilot.values()) / 60, 2))
