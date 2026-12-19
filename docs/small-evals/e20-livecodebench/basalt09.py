"""Recount exact text matches and timing summaries. Python 3, no model required."""
import csv
from pathlib import Path
from statistics import median

with Path(__file__).with_suffix(".csv").open(encoding="utf8") as f:
    rows = list(csv.DictReader(f))

order = ["default1", "fixed1", "pin1", "pin2", "fixed2", "default2", "constant1", "constant2"]
positions = [(m, str(r), str(i)) for m in ("zero", "sample")
             for r in (1, 2) for i in (6, 22, 48, 25, 84, 73)]
assert len(rows) == 192
groups = {}
for index, row in enumerate(rows):
    tag = order[index // 24]
    assert tag == row["launch"] and int(row["position"]) == index % 24 + 1
    key = row["mode"], row["repeat"], row["ordinal"]
    assert key == positions[index % 24]
    assert int(row["text_group"]) > 0 and float(row["decode_tps"]) > 0
    groups[tag, *key] = row["text_group"]


def matches(profile, mode):
    within = sum(groups[profile + start, m, "1", i] == groups[profile + start, m, "2", i]
                 for start in "12" for m, rep, i in positions if m == mode and rep == "1")
    across = sum(groups[profile + "1", m, rep, i] == groups[profile + "2", m, rep, i]
                 for m, rep, i in positions if m == mode)
    return within, across


def rate(tag, field="decode_tps"):
    return median(float(r[field]) for r in rows
                  if r["launch"].startswith(tag) and int(r["position"]) > 1)


for profile in ("default", "fixed", "pin", "constant"):
    for mode in ("zero", "sample"):
        a, b = matches(profile, mode)
        print(profile, mode, f"within {a}/12, across {b}/12")
    print("native tok/s", rate(profile, "native_tps"),
          "startup slots", [rows[order.index(profile + n) * 24]["startup_slots"] for n in "12"])
    print("decode tok/s", rate(profile), "starts", rate(profile + "1"), rate(profile + "2"),
          "wall s", rate(profile, "wall_s"), "expert hit %", rate(profile, "expert_hit_pct"))
print("Swap-off decode change vs reproducible alone %.2f%%" % (100 * (rate("pin") / rate("fixed") - 1)))
