"""Summarize reduced rows. Missing cells are never scored as successes."""

import json
import statistics
import sys
from pathlib import Path

DESIGN = json.loads(Path(__file__).with_name("design.json").read_text())


def summarize(rows):
    pairs = {
        (i, b + i)
        for i in range(1, len(DESIGN["lines"]) + 1)
        for b in DESIGN["seed_bases"]
    }
    arms = {arm: {} for arm in DESIGN["arms"]}
    for row in rows:
        key = row["line"], row["seed"]
        bucket = arms[row["arm"]]
        if (
            key not in pairs
            or key in bucket
            or row["status"] not in {"ok", "silent", "error"}
        ):
            raise ValueError("Invalid or duplicate trial")
        bucket[key] = row
    result = {}
    for arm, bucket in arms.items():
        good = [r for r in bucket.values() if r["status"] == "ok"]
        delta = []
        for key, row in bucket.items():
            base = arms["default"].get(key)
            if base and base["status"] == row["status"] == "ok":
                delta.append(row["spread_db"] - base["spread_db"])
        result[arm] = dict(
            missing=len(pairs) - len(bucket),
            failed=len(bucket) - len(good),
            transcript_matches=sum(r["exact"] for r in good),
            review=sum(r["review"] for r in good),
            clipped=sum(r["clipped"] for r in good),
            paired=len(delta),
            median_spread_change_db=round(statistics.median(delta), 2)
            if delta
            else None,
        )
    return result


if __name__ == "__main__":
    print(json.dumps(summarize(json.loads(Path(sys.argv[1]).read_text())), indent=2))
