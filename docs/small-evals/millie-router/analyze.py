"""Recompute timing and paired prediction totals from selected per-run metrics."""

import json
import statistics
from pathlib import Path


def summarize(rows):
    timed = {}
    paired = dict.fromkeys(("neither", "learned_only", "stock_only", "both"), 0)
    seen = set()
    for r in rows:
        i, arm = r["prompt"], r["arm"]
        assert (i, arm) not in seen
        seen.add((i, arm))
        assert 0 <= r["matched"] <= r["selected"] <= r["windows"]
        assert r["windows"] == 39 * r["rounds"] > 0
        assert r["rounds"] + r["accepted"] == r["n"]
        assert 0 <= r["accepted"] <= r["proposed"]
        assert r["expert_slots"] == 6000 and r["cache_gib"] == 9.89
        if arm == "audit":
            assert sum(r[k] for k in paired) == r["windows"]
            for k in paired:
                assert r[k] >= 0
                paired[k] += r[k]
        else:
            assert arm in ("stock", "learned") and r["tps"] > 0
            timed.setdefault(i, {})[arm] = r
    assert seen == {(i, arm) for i in range(4) for arm in ("stock", "learned")} | {
        (4, "audit"),
        (5, "audit"),
    }
    assert sum(paired.values()) and timed
    ratios = []
    for pair in timed.values():
        a, b = pair["stock"], pair["learned"]
        assert a["n"] == b["n"]
        ratios.append(100 * (b["tps"] / a["tps"] - 1))
    return dict(
        pairs=len(timed),
        identical=sum(
            p["stock"]["output_sha256"] == p["learned"]["output_sha256"]
            for p in timed.values()
        ),
        median_tps={
            a: statistics.median(p[a]["tps"] for p in timed.values())
            for a in ("stock", "learned")
        },
        paired_speed_change_pct=[round(x, 3) for x in ratios],
        median_change_pct=round(statistics.median(ratios), 3),
        paired_counts=paired,
        audit_opportunities=sum(paired.values()),
        stock_matches=paired["both"] + paired["stock_only"],
        learned_matches=paired["both"] + paired["learned_only"],
    )


if __name__ == "__main__":
    rows = json.loads(Path(__file__).with_name("metrics.json").read_text())
    print(json.dumps(summarize(rows), indent=2))
