"""Recount equality of the two returned text fields on 128-token probes."""
import csv
from pathlib import Path

with Path(__file__).with_name("replay.csv").open(encoding="utf8") as source:
    rows = list(csv.DictReader(source))

groups = {}
for row in rows:
    key = row["first"], row["second"]
    assert row["exact"] in ("0", "1")
    group = groups.setdefault(key, {})
    ordinal = int(row["ordinal"])
    assert ordinal not in group
    group[ordinal] = int(row["exact"])

expected = {(f"{kv}-{mode}-1", f"{kv}-{mode}-2")
            for kv in ("plain", "fp16") for mode in ("zero", "tiny")}
expected.add(("plain-zero-1", "default2-zero"))
expected.update((f"fixed1-{m}", f"fixed2-{m}") for m in ("zero", "sample"))
expected.update((f"pin-{m}-1", f"pin-{m}-2") for m in ("zero", "sample"))
expected.update((f"pin-{m}", f"restart-{m}") for m in ("zero-1", "zero-2", "sample-1"))
assert groups.keys() == expected
for pair, values in groups.items():
    assert set(values) == {6, 22, 48, 25, 84, 73}
    print(*pair, f"{sum(values.values())}/6")
