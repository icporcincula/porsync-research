from pathlib import Path
import csv

rows = list(csv.DictReader(Path(__file__).with_suffix(".csv").open(encoding="utf8")))
assert len(rows) == 45
for arm in ("base", "high", "low"):
    subset = [r for r in rows if r["arm"] == arm]
    assert len(subset) == len({r["row"] for r in subset}) == 15
    for group, size in (("capped", 10), ("control", 5)):
        batch = [r for r in subset if r["group"] == group]
        assert len(batch) == size
        assert {r["row"] for r in batch} == {r["row"] for r in rows if r["group"] == group}
        print(arm, group, "code", sum(int(r["code"]) for r in batch),
              "passes", [r["row"] for r in batch if int(r["passed"])],
              "wraps", sum(int(r["wrap"]) for r in batch),
              "minutes", round(sum(float(r["seconds"]) for r in batch) / 60, 2))
