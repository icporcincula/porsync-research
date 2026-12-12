"""Offline analysis of balanced, repeated task comparisons."""

import json
import random
from collections import Counter, defaultdict
from pathlib import Path

from .integrity import check_manifest, make_manifest, sha256


def read_rows(path):
    with Path(path).open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream]


def load_study(directory, arm_key):
    directory = Path(directory)
    plan = json.loads((directory / "plan.json").read_text(encoding="utf-8"))
    rows = read_rows(directory / "rows.jsonl")
    validate_rows(rows, plan, arm_key)
    return plan, rows


def validate_rows(rows, plan, arm_key):
    """Require one boolean result per planned repeat, arm and task."""
    order = plan["order"]
    repeats = range(1, plan["repeats"] + 1)
    if not repeats or set(order) != {f"repeat{i}" for i in repeats} or not plan["arms"]:
        raise ValueError("invalid repeat or arm plan")
    tasks = set(order["repeat1"])
    if not tasks or any(set(ids) != tasks or len(ids) != len(tasks) for ids in order.values()):
        raise ValueError("inconsistent or duplicate planned tasks")
    pending = {(i, a, t) for i in repeats for a in plan["arms"] for t in tasks}
    for i, row in enumerate(rows, 1):
        key = row.get("rep"), row.get(arm_key), row.get("task_id")
        if type(key[0]) is not int or key not in pending:
            raise ValueError(f"row {i}: duplicate or unplanned key {key}")
        if not isinstance(row.get("success"), bool):
            raise ValueError(f"row {i}: expected boolean success")
        pending.remove(key)
    if pending:
        raise ValueError(f"missing {len(pending)} planned rows, including {min(pending)}")


def failure_counts(rows, arm_key):
    """Include the success category when it is recorded as a failure_code."""
    counts = defaultdict(Counter)
    for row in rows:
        counts[row[arm_key]][row["failure_code"]] += 1
    return {arm: dict(counter) for arm, counter in counts.items()}


def noninferior(lower_bound, margin):
    if not 0 <= margin <= 1:
        raise ValueError("expected a probability margin between zero and one")
    return lower_bound >= -margin


def paired_bootstrap(rows, arm_key, left, right, *, seed, resamples=10000,
                     method="task"):
    """Return the rounded success difference and paired percentile interval.

    task averages paired task rates. pooled subtracts overall rates. Each
    follows its released upper percentile rank, even on balanced panels.
    """
    if left == right or method not in ("task", "pooled") or resamples < 40:
        raise ValueError("expected distinct arms, task or pooled method and >=40 draws")
    pairs = defaultdict(lambda: {left: {}, right: {}})
    for row in rows:
        arm = row[arm_key]
        if arm in (left, right):
            outcomes = pairs[row["task_id"]][arm]
            if row["rep"] in outcomes:
                raise ValueError("duplicate repeat")
            outcomes[row["rep"]] = row["success"]
    if not pairs or any(p[left].keys() != p[right].keys() for p in pairs.values()):
        raise ValueError("expected paired repeats")
    clusters = []
    for task in sorted(pairs):
        a, b = pairs[task][left], pairs[task][right]
        clusters.append((sum(a.values()), sum(b.values()), len(a)))

    if method == "task":
        values = [x / n - y / n for x, y, n in clusters]

        def statistic(sample):
            return sum(sample) / len(sample)
    else:
        values = clusters

        def statistic(sample):
            x, y, n = map(sum, zip(*sample))
            return x / n - y / n

    rng = random.Random(seed)
    size = len(values)
    draws = sorted(statistic([values[rng.randrange(size)] for _ in range(size)])
                   for _ in range(resamples))
    low = int(.025 * resamples)
    high = int(.975 * resamples) - (1 if method == "task" else 0)
    return {"n_tasks": size, "point": round(statistic(values), 3),
            "ci95": [round(draws[low], 3), round(draws[high], 3)]}
