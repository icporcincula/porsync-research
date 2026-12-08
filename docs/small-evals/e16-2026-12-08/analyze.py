"""Recompute E16 aggregate arithmetic only; no inference or independent rescoring."""
import json
from pathlib import Path


def analyze(data):
    local = data["local"]
    assert len(local) == 11
    for value in local.values():
        assert value["attempts"] == 51 and value["function_tasks"] == 50
        assert 0 <= value["function_top5_hits"] <= value["function_tasks"]
    assert len(data["frontier"]) == 6
    for key, value in data["frontier"].items():
        assert value["attempts"] == (20 if key.startswith("rep-") else 51)
        assert value["function_tasks"] == (19 if key.startswith("rep-") else 50)
    proxies = {}
    for arm in ["D", "G"]:
        v = local[arm]
        proxies[arm] = {
            "average_tool_output_characters_rounded": round(v["tool_output_characters_sum"] / v["attempts"]),
            "average_prompt_tokens_including_replays_rounded": round(v["prompt_tokens_including_replays_sum"] / v["attempts"]),
        }
    assert data["repeat"]["g"] == {"function_tasks": 19, "function_at1_score_changes": 3}
    return {
        "status": "exploratory_null_no_confirmatory_freeze",
        "human_scorer_audit": "outstanding",
        "local_top5_hits": {k: v["function_top5_hits"] for k, v in sorted(local.items())},
        "function_denominator": 50,
        "reading_proxies": proxies,
        "frontier": data["frontier"],
        "repeat": data["repeat"],
        "limits": "Saved aggregate accounting only; distinct-output-token endpoint unavailable; no arm ranking or independent rescoring.",
    }


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    actual = analyze(json.loads((root / "aggregate-input.json").read_text()))
    expected = json.loads((root / "analysis.json").read_text())
    assert actual == expected, "Saved analysis differs"
    print(json.dumps(actual, indent=2))
    print("E16 analysis reproduces exactly; no inference or rescoring.")
