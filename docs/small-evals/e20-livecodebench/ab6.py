"""Offline accounting for the paused protocol and separate six-problem diagnostic."""
import csv
from collections import Counter
from pathlib import Path


def load(name):
    with Path(__file__).with_name(name).open(encoding="utf8") as source:
        return list(csv.DictReader(source))


def count(rows, key):
    return sum(int(r[key]) for r in rows)


def checkpoint():
    rows = load("paused488.csv")
    assert len(rows) == 488
    blocks = {}
    for block, size in (("gemma26_r1", 175), ("qwen4_r1", 175), ("qwen4_r2", 138)):
        batch = [r for r in rows if r["block"] == block]
        assert [int(r["row"]) for r in batch] == list(range(1, size + 1))
        assert all((r["finish"] == "length") == (int(r["tokens"]) == 32768) for r in batch)
        missing = [r for r in batch if not int(r["code"])]
        assert all(r["finish"] == "length" and r["reasoning"] == "1" for r in missing)
        print(block, size, "capped", sum(r["finish"] == "length" for r in batch),
              "no code", len(missing), "empty final", size - count(batch, "answer"),
              "seconds without code", round(sum(float(r["seconds"]) for r in missing), 1),
              "total seconds", round(sum(float(r["seconds"]) for r in batch), 1))
        blocks[block] = batch
    pairs = list(zip(blocks["qwen4_r1"], blocks["qwen4_r2"]))
    assert all(a["difficulty"] == b["difficulty"] for a, b in pairs)
    print("Qwen code present R1/R2", Counter(a["code"] + b["code"] for a, b in pairs))
    print("Missing twice", Counter(a["difficulty"] for a, b in pairs if a["code"] == b["code"] == "0"))


def diagnostic():
    rows = load("ab6.csv")
    assert len(rows) == 24
    for arm in ("draft", "plain", "fp16", "gguf"):
        batch = [r for r in rows if r["arm"] == arm]
        assert sorted(int(r["row"]) for r in batch) == [6, 22, 25, 48, 73, 84]
        assert all(int(r["passed"]) <= int(r["code"]) and int(r["tokens"]) <= 8192 for r in batch)
        assert {r["row"] for r in batch if r["group"] == "capped"} == {"22", "25", "73"}
        print(arm, "code", count(batch, "code"), "passes", count(batch, "passed"),
              "passed rows", [r["row"] for r in batch if int(r["passed"])],
              "greedy matches", count(batch, "greedy_matches_plain") if arm != "gguf" else "n/a",
              "length", sum(r["finish"] == "length" for r in batch),
              "seconds", round(sum(float(r["seconds"]) for r in batch), 1))


if __name__ == "__main__":
    checkpoint()
    diagnostic()

    repeats = load("ab6_repeat.csv")
    assert len(repeats) == 12
    for k in ("20", "1"):
        group = [r for r in repeats if r["top_k"] == k]
        assert sorted(int(r["row"]) for r in group) == [6, 22, 25, 48, 73, 84]
        print("temperature 0, top_k", k, "matches out of six",
              {key: count(group, key) for key in ("draft_repeat", "plain_repeat", "cross_first", "cross_second")})
