"""E59 calibration accounting from the reduced rows (no model calls). Writes summary.json next to this file."""
import collections, json
from pathlib import Path

here = Path(__file__).resolve().parent
rows = [json.loads(l) for l in (here / "rows.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
cells = collections.OrderedDict()
for r in rows:
    key = f"{r['run']}|budget={r['ctx_budget']}|arm={r['e59_arm']}"
    c = cells.setdefault(key, {"attempts": 0, "success": 0, "failures": collections.Counter(), "collapse_calls": 0, "retrieve_calls": 0})
    c["attempts"] += 1
    c["success"] += r["failure_code"] == "success"
    if r["failure_code"] != "success":
        c["failures"][r["failure_code"]] += 1
    c["collapse_calls"] += r["collapse_calls"] or 0
    c["retrieve_calls"] += r["retrieve_calls"] or 0
out = {k: {**v, "failures": dict(v["failures"])} for k, v in cells.items()}
pairs = {}
for key, v in out.items():
    run, bud, arm = key.split("|")
    if arm == "arm=A" and f"{run}|{bud}|arm=B" in out:
        b = out[f"{run}|{bud}|arm=B"]
        if v["attempts"] == b["attempts"]:
            pairs[f"{run}|{bud}"] = {"A": v["success"], "B": b["success"], "n": v["attempts"],
                                     "A_minus_B": round((v["success"] - b["success"]) / v["attempts"], 3),
                                     "meets_rule_any_n": b["success"] / b["attempts"] < 0.70 and (v["success"] - b["success"]) / v["attempts"] >= 0.20}
            pairs[f"{run}|{bud}"]["meets_rule"] = pairs[f"{run}|{bud}"]["meets_rule_any_n"] and v["attempts"] >= 12  # full 12-task pools only
summary = {"attempts": len(rows), "cells": out, "A_B_pairs": pairs, "any_cell_meets_rule": any(p["meets_rule"] for p in pairs.values()),
           "cells_meeting_rule_at_any_n": [k for k, p in pairs.items() if p["meets_rule_any_n"]],
           "arm_C_attempts": sum(v["attempts"] for k, v in out.items() if k.endswith("arm=C")),
           "arm_C_collapse_calls": sum(v["collapse_calls"] for k, v in out.items() if k.endswith("arm=C"))}
(here / "summary.json").write_text(json.dumps(summary, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({k: summary[k] for k in ("attempts", "any_cell_meets_rule", "arm_C_attempts", "arm_C_collapse_calls")}))
