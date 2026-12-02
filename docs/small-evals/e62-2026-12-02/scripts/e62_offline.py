"""E62 planning and row accounting only. No runtime, network or GPU access."""

import argparse
import itertools
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "plan.json"


def validate_plan(plan):
    if plan["study"] != "E62" or plan["execution_authorized"] is not False:
        raise ValueError("This tool only accepts execution-disabled E62 drafts")
    if plan["status"] != "draft_unfrozen_unrun":
        raise ValueError("Expected unfrozen, unrun planning status")
    arms = plan["arms"]
    if [arm["id"] for arm in arms] != ["A", "B", "C"]:
        raise ValueError("Expected ordered unique arms A/B/C")
    if arms[0] != {"id": "A", "engine": "llama.cpp", "kv_k": "q8_0", "kv_v": "q8_0"}:
        raise ValueError("A must use explicit Q8 K/V")
    for arm, kv in zip(arms[1:], ["q8_0", "q4_0"]):
        if arm["engine"] != "HyperStrata" or arm["kv"] != kv:
            raise ValueError("B/C must be the same HyperStrata with Q8/Q4 KV")
    common = plan["common"]
    for key in ("draft", "expert_pruning", "persistent_expert_profile", "prefix_cache"):
        if common[key] is not False:
            raise ValueError(f"Primary control must be disabled: {key}")
    expected = {"--no-draft": True, "--tail-skip": 0, "--skip-weight": 0,
                "--cache-bias": 0, "--prompt-cache": 0, "--conversation-cache-mib": 0}
    for key, value in expected.items():
        if plan["hyperstrata_controls"].get(key) != value:
            raise ValueError(f"Invalid control: {key}")
    dev = plan["development"]
    if dev["probe_count"] != 6 or dev["repeats"] != 2:
        raise ValueError("Schedule design requires six probes and two repeats")
    cells = dev["cells"]
    if len(cells) != 3 or len({c["id"] for c in cells}) != 3:
        raise ValueError("Expected three unique context cells")
    for cell in cells:
        if not 0 < cell["target_input_tokens"] < cell["context_tokens"] - dev["output_cap_tokens"]:
            raise ValueError("Input plus output must fit configured context")


def schedule(plan):
    validate_plan(plan)
    permutations = list(itertools.permutations("ABC"))
    rows = []
    for cell in plan["development"]["cells"]:
        for repeat in (1, 2):
            for probe, order in enumerate(permutations, 1):
                if repeat == 2:
                    order = order[::-1]
                for arm in order:
                    key = f"dev:{cell['id']}:p{probe:02d}:r{repeat}:{arm}"
                    rows.append({"key": key, "stage": "development", "cell": cell["id"],
                                 "probe": f"p{probe:02d}", "repeat": repeat, "arm": arm,
                                 "sequence": len(rows) + 1})
    return rows


def summarize(plan, rows):
    """Account for all scheduled development attempts; never issue an eval decision."""
    planned = {row["key"]: row for row in schedule(plan)}
    seen = set()
    groups = {}
    censored = 0
    for row in rows:
        key = row["key"]
        if key not in planned or key in seen:
            raise ValueError(f"Unexpected or duplicate attempt: {key}")
        seen.add(key)
        spec = planned[key]
        for field in ("stage", "cell", "probe", "repeat", "arm"):
            if row[field] != spec[field]:
                raise ValueError(f"Schedule mismatch: {key}/{field}")
        seconds = row["elapsed_seconds"]
        if isinstance(seconds, bool) or not isinstance(seconds, (int, float)) or not math.isfinite(seconds) or seconds <= 0:
            raise ValueError("Elapsed seconds must be finite and positive, including failures")
        status = row["status"]
        if status not in {"completed", "timeout", "error", "resource_stop", "interrupted"}:
            raise ValueError(f"Invalid status: {status}")
        if type(row["passed"]) is not bool or (row["passed"] and status != "completed"):
            raise ValueError("Only completed attempts can pass; passed must be boolean")
        censored += status in {"resource_stop", "interrupted"}
        group = groups.setdefault(f"{spec['cell']}:{spec['arm']}", {"attempts": 0, "passes": 0, "elapsed_seconds": 0.0})
        group["attempts"] += 1
        group["passes"] += row["passed"]
        group["elapsed_seconds"] += seconds
    missing = sorted(set(planned) - seen)
    complete = not missing and not censored
    for group in groups.values():
        # Partial rates are deliberately unavailable: early passing rows bias throughput.
        group["verified_probes_per_hour"] = 3600 * group["passes"] / group["elapsed_seconds"] if complete else None
    return {"study": "E62", "stage": "development", "accounting": "complete" if complete else "incomplete",
            "decision": "not_implemented_development_only", "planned": len(planned),
            "observed": len(seen), "missing": missing, "censored": censored, "groups": groups}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["check", "schedule", "summarize"])
    parser.add_argument("--plan", type=Path, default=PLAN)
    parser.add_argument("--rows", type=Path, help="Saved development JSONL; no endpoint requests")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    plan = json.loads(args.plan.read_text(encoding="utf-8"))
    validate_plan(plan)
    if args.command == "check":
        result = {"study": "E62", "valid_draft": True, "execution_authorized": False,
                  "planned_development_attempts": len(schedule(plan)),
                  "unresolved_pins": [k for k, v in plan.items() if v is None]}
    elif args.command == "schedule":
        result = {"execution_authorized": False, "status": "planning_only", "attempts": schedule(plan)}
    else:
        if args.rows is None:
            parser.error("summarize requires --rows")
        rows = [json.loads(line) for line in args.rows.read_text(encoding="utf-8").splitlines() if line.strip()]
        result = summarize(plan, rows)
    output = json.dumps(result, indent=2, allow_nan=False) + "\n"
    if args.out:
        # Exclusive creation preserves prior schedules/results and unrelated files.
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(output)
        print(f"Wrote offline artifact: {args.out}")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
