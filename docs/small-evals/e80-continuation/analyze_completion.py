"""Count completion paths from reduced results. Optional second argument checks private artifacts."""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path


def read(path):
    return json.loads(path.read_bytes())


def ledger(root):
    events = {}
    for line in (root / "ledger.jsonl").read_bytes().splitlines():
        event = json.loads(line)
        if event["phase"] in ("replay", "grade") and event["event"] in ("done", "pass", "fail", "unstable"):
            events[event["unit"], event["phase"]] = event
    return events


def check_trace(root, events, row):
    unit = row["unit"]
    task, draw, arm = unit.split("/")
    folder = root / task / "draws" / draw / arm
    run = read(folder / "result.json")
    grade = read(folder / "grade.json")
    digest = hashlib.sha256((folder / "final.diff").read_bytes()).hexdigest()
    if not (unit == run["unit"] and digest == run["final_diff_sha256"] == row["final_diff_sha256"]
            and events[unit, "replay"]["outcome"] == run["outcome"]
            and run["outcome"][:2] == row["outcome"]
            and events[unit, "grade"]["event"] == grade["verdict"] == row["grade"]["verdict"]):
        raise ValueError(unit)
    calls = set()
    last = "missing"
    for line in (folder / "transcript.jsonl").read_bytes().splitlines():
        message = json.loads(line)
        for call in message.get("tool_calls") or []:
            if call["function"]["name"] == "run_tests":
                calls.add(call["id"])
        if message.get("role") == "tool" and message.get("tool_call_id") in calls:
            last = "green" if message["content"].splitlines()[:1] == ["exit 0"] else "other"
    return last


def main(source, raw=None):
    rows = read(source)["units"]
    if len(rows) != 360 or len({r["unit"] for r in rows}) != 360:
        raise ValueError("Expected 360 unique continuations")
    events = ledger(raw) if raw else {}
    counts, traces = Counter(), Counter()
    for row in rows:
        status, reason = row["outcome"]
        path = "blocked" if status != "done" else (reason or "explicit")
        verdict = row["grade"]["verdict"]
        empty = row["final_diff_sha256"] == hashlib.sha256(b"").hexdigest()
        if empty != (not row["final_files"]):
            raise ValueError(row["unit"])
        counts[path, verdict, "empty" if empty else "edited"] += 1
        if raw:
            last = check_trace(raw, events, row)
            if status == "done":
                traces[path, verdict, last] += 1
    for label, table in (("result", counts), ("last_visible_test", traces)):
        for key, count in sorted(table.items()):
            print(label, *key, count)


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
