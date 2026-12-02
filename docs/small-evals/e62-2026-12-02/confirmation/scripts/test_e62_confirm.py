import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import e62_confirm as C  # noqa: E402

IDS = [f"t{i:02d}" for i in range(24)]


def make_rows(speed, p_success, seed_offset=0):
    """speed: arm -> seconds per attempt; p_success: arm -> fraction of tasks solved (deterministic by task index)."""
    rows = []
    for r in C.schedule(IDS):
        idx = int(r["task_id"][1:])
        ok = (idx * 7 + seed_offset) % 24 < round(p_success[r["arm"]] * 24)
        rows.append({**r, "seconds": speed[r["arm"]] * (1 + 0.1 * (idx % 3)), "status": "completed", "success": ok})
    return rows


def test_schedule_shape_and_determinism():
    s = C.schedule(IDS)
    assert len(s) == 144 and len({r["key"] for r in s}) == 144
    assert [r["block"] for r in s][::24] == [1, 2, 3, 4, 5, 6]
    assert s == C.schedule(list(reversed(IDS)))  # input order does not matter
    r1 = [r["task_id"] for r in s if r["block"] == 1]
    r2 = [r["task_id"] for r in s if r["block"] == 4]
    assert r2 == r1[::-1]


def test_duplicate_ids_rejected():
    with pytest.raises(ValueError):
        C.schedule(["a", "a"])


def test_incomplete_returns_no_decision():
    rows = make_rows({"A": 100, "B": 50, "C": 50}, {"A": .8, "B": .8, "C": .8})[:-1]
    out = C.analyze(IDS, rows, resamples=200)
    assert out["decision"] == "incomplete" and len(out["missing"]) == 1


def test_censored_blocks_decision():
    rows = make_rows({"A": 100, "B": 50, "C": 50}, {"A": .8, "B": .8, "C": .8})
    rows[3] = {**rows[3], "status": "resource_stop", "success": False}
    assert C.analyze(IDS, rows, resamples=200)["accounting"] == "incomplete"


@pytest.mark.parametrize("bad", [{"seconds": 0}, {"seconds": float("nan")}, {"status": "weird"},
                                 {"status": "timeout", "success": True}, {"success": 1}])
def test_bad_rows_raise(bad):
    rows = make_rows({"A": 100, "B": 50, "C": 50}, {"A": .8, "B": .8, "C": .8})
    rows[0] = {**rows[0], **bad}
    with pytest.raises(ValueError):
        C.analyze(IDS, rows, resamples=50)


def test_duplicate_row_raises():
    rows = make_rows({"A": 100, "B": 50, "C": 50}, {"A": .8, "B": .8, "C": .8})
    rows[1] = copy.deepcopy(rows[0])
    with pytest.raises(ValueError):
        C.analyze(IDS, rows, resamples=50)


def test_clear_speedup_is_promising():
    rows = make_rows({"A": 100, "B": 40, "C": 40}, {"A": .8, "B": .8, "C": .8})
    out = C.analyze(IDS, rows, resamples=1000)
    assert out["contrasts"]["B_vs_A"]["decision"] == "promising"
    assert out["contrasts"]["B_vs_A"]["throughput_ratio"] == pytest.approx(2.5, rel=0.01)
    assert out["contrasts"]["C_vs_B"]["decision"] == "inconclusive"


def test_no_difference_is_inconclusive():
    rows = make_rows({"A": 100, "B": 100, "C": 100}, {"A": .8, "B": .8, "C": .8})
    out = C.analyze(IDS, rows, resamples=1000)
    assert all(c["decision"] == "inconclusive" for c in out["contrasts"].values())


def test_accuracy_collapse_beats_speed():
    rows = make_rows({"A": 100, "B": 30, "C": 30}, {"A": .9, "B": .3, "C": .9})
    out = C.analyze(IDS, rows, resamples=1000)
    assert out["contrasts"]["B_vs_A"]["decision"] == "accuracy_loss"
    assert out["contrasts"]["C_vs_A"]["decision"] == "promising"


def test_slower_arm_flagged():
    rows = make_rows({"A": 50, "B": 150, "C": 150}, {"A": .8, "B": .8, "C": .8})
    assert C.analyze(IDS, rows, resamples=1000)["contrasts"]["B_vs_A"]["decision"] == "slower"


def test_failures_count_in_time_not_numerator():
    rows = make_rows({"A": 100, "B": 100, "C": 100}, {"A": .5, "B": .5, "C": .5})
    out = C.analyze(IDS, rows, resamples=100)
    for arm in "ABC":
        a = out["arms"][arm]
        assert a["attempts"] == 48 and a["verified_tasks_per_hour"] == pytest.approx(3600 * a["successes"] / a["seconds"])


def test_analysis_is_reproducible():
    rows = make_rows({"A": 100, "B": 60, "C": 70}, {"A": .8, "B": .75, "C": .7})
    assert C.analyze(IDS, rows, resamples=500) == C.analyze(IDS, rows, resamples=500)


def test_zero_success_baseline_does_not_crash():
    rows = make_rows({"A": 100, "B": 60, "C": 60}, {"A": 0, "B": 0.8, "C": 0.8})
    out = C.analyze(IDS, rows, resamples=300)
    assert out["contrasts"]["B_vs_A"]["decision"] in {"inconclusive", "promising", "slower", "accuracy_loss"}
