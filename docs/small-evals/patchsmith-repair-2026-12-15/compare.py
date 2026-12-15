"""Audit the complete paired matrix and print descriptive summaries."""

import json
import statistics as st
from pathlib import Path

rows = json.loads(Path(__file__).with_name("rows.json").read_bytes())
assert len(rows) == 60
pairs = {(r["i"], r["arm"]): r for r in rows}
assert set(pairs) == {(i, a) for i in range(20) for a in "PAW"}
for i in range(20):
    for key in ("base", "prompt_sha256", "module_sha256", "check_sha256"):
        assert len({pairs[i, a][key] for a in "PAW"}) == 1
for a in "PAW":
    group = [pairs[i, a] for i in range(20)]
    assert all(
        not r["pass"]
        or (r["changed"] and r["contract"] and not r["other_files"] and r["exit"] == 0)
        for r in group
    )
    times = sorted(r["seconds"] for r in group)
    print(
        a,
        "verified",
        sum(r["pass"] for r in group),
        "median",
        round(st.median(times), 3),
        "p90 (nearest rank)",
        times[17],
        "nonzero exits",
        sum(r["exit"] != 0 for r in group),
        "no change",
        sum(not r["changed"] for r in group),
        "reported success without passing",
        sum(r["reported_success"] is True and not r["pass"] for r in group),
        "AST matches",
        sum(r["same_ast"] for r in group),
    )
    print(
        "By project",
        [
            sum(r["pass"] for r in group[start:end])
            for start, end in [(0, 7), (7, 14), (14, 20)]
        ],
    )
    print("Failed case indices", [r["i"] for r in group if not r["pass"]])
    if a != "P":
        diffs = [
            int(pairs[i, "P"]["pass"]) - int(pairs[i, a]["pass"]) for i in range(20)
        ]
        print("Patchsmith only", diffs.count(1), "alternative only", diffs.count(-1))

    for key in [
        "gitignore_created",
        "tool_artifacts",
        "api_error",
        "summarizer_warning",
        "added_import",
    ]:
        print(key, sum(r[key] for r in group))
    print(
        "Verified without new imports",
        sum(r["pass"] and not r["added_import"] for r in group),
    )
    print("Syntax check passed", sum(r.get("syntax_check") == "passed" for r in group))
    print(
        "Verified on tasks without API errors",
        sum(
            r["pass"] and all(not pairs[r["i"], other]["api_error"] for other in "PAW")
            for r in group
        ),
    )
