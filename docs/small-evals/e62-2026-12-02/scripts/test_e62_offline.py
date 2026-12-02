"""CPU-only negative controls for E62 planning and failure-inclusive accounting."""

import copy
import json
import unittest
from collections import Counter

from e62_offline import PLAN, schedule, summarize, validate_plan


class OfflineTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(PLAN.read_text(encoding="utf-8"))
        self.rows = [dict(row, elapsed_seconds=10, status="completed", passed=True)
                     for row in schedule(self.plan)]

    def test_balanced_unique_schedule(self):
        self.assertEqual(len(self.rows), 108)
        self.assertEqual(len({r["key"] for r in self.rows}), 108)
        for cell in ("short", "medium", "long"):
            for repeat in (1, 2):
                rows = [r for r in self.rows if r["cell"] == cell and r["repeat"] == repeat]
                positions = Counter((r["arm"], i % 3) for i, r in enumerate(rows))
                self.assertEqual(set(positions.values()), {2})

    def test_failures_stay_in_time(self):
        for row in self.rows:
            if row["probe"] == "p01":
                row.update(passed=False, status="timeout", elapsed_seconds=100)
        result = summarize(self.plan, self.rows)
        self.assertEqual(result["accounting"], "complete")
        self.assertEqual(result["groups"]["short:A"]["elapsed_seconds"], 300)
        self.assertEqual(result["groups"]["short:A"]["verified_probes_per_hour"], 120)

    def test_partial_no_rate(self):
        result = summarize(self.plan, self.rows[:-1])
        self.assertEqual(result["accounting"], "incomplete")
        self.assertTrue(all(g["verified_probes_per_hour"] is None for g in result["groups"].values()))

    def test_censoring_no_rate(self):
        self.rows[0].update(status="resource_stop", passed=False)
        self.assertEqual(summarize(self.plan, self.rows)["accounting"], "incomplete")

    def test_reject_duplicates_and_unknown_keys(self):
        with self.assertRaises(ValueError):
            summarize(self.plan, self.rows + self.rows[:1])
        self.rows[0]["key"] = "unexpected"
        with self.assertRaises(ValueError):
            summarize(self.plan, self.rows)

    def test_reject_arm_mismatch(self):
        self.rows[0]["arm"] = "C"
        with self.assertRaises(ValueError):
            summarize(self.plan, self.rows)

    def test_reject_invalid_elapsed(self):
        for seconds in (0, -1, float("nan"), float("inf"), True):
            with self.subTest(seconds=seconds), self.assertRaises(ValueError):
                rows = copy.deepcopy(self.rows)
                rows[0]["elapsed_seconds"] = seconds
                summarize(self.plan, rows)

    def test_reject_false_success(self):
        self.rows[0]["status"] = "error"
        with self.assertRaises(ValueError):
            summarize(self.plan, self.rows)

    def test_reject_execution_or_approximation(self):
        self.plan["execution_authorized"] = True
        with self.assertRaises(ValueError):
            validate_plan(self.plan)
        self.plan["execution_authorized"] = False
        self.plan["hyperstrata_controls"]["--tail-skip"] = 6
        with self.assertRaises(ValueError):
            validate_plan(self.plan)


if __name__ == "__main__":
    unittest.main()
