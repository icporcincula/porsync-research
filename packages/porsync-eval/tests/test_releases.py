"""Study-specific reporting stays outside the shared package."""

import json
from pathlib import Path
from statistics import mean, median

import porsync_eval as pe

STUDIES = Path(__file__).resolve().parents[3] / "docs" / "small-evals"


def saved(folder):
    return json.loads((folder / "analysis.json").read_text(encoding="utf-8"))


def test_e76():
    folder = STUDIES / "context-budget-2026-12-11"
    pe.check_manifest(folder / "FILES.json")
    plan, rows = pe.load_study(folder, "e76_arm")
    assert plan["analysis_seed"] == 7602
    result = {"failure_codes": pe.failure_counts(rows, "e76_arm"), "diff_vs_B30": {}}
    for arm in plan["arms"]:
        group = [r for r in rows if r["e76_arm"] == arm]
        metrics = {
            "n_rows": len(group),
            "pass_rate": round(mean(r["success"] for r in group), 3),
            "median_secs": round(median(r["task_seconds"] for r in group), 1),
            "median_turns": median(r["turns"] for r in group),
            "median_max_prompt_tokens": median(r["max_prompt_tokens"] for r in group),
            "mean_compactions": round(mean(r["compactions"] for r in group), 2),
            "attempts_with_compaction": sum(r["compactions"] > 0 for r in group),
            "median_initial_context_est": median(r["initial_context_est"] for r in group),
            "context_budget_stops": sum(r["reason"] == "context_budget" for r in group),
        }
        for name, value in metrics.items():
            result.setdefault(name, {})[arm] = value
        if arm != "B30":
            diff = pe.paired_bootstrap(rows, "e76_arm", arm, "B30", method="pooled",
                                       seed=plan["analysis_seed"], resamples=10000)
            result["diff_vs_B30"][arm] = [diff["point"], diff["ci95"]]
    assert result == saved(folder)


def brief_metrics(steps):
    indexed = {(r["rep"], r["task_id"], r["arm"]): r for r in steps}
    assert len(indexed) == len(steps)
    pairs = [(r, indexed[rep, task, "O"]) for (rep, task, arm), r in indexed.items()
             if arm == "P"]
    weight = {}
    for key in ("total_tokens", "uncached_tokens", "secs", "tools", "requests"):
        values = [(p[key], o[key]) for p, o in pairs if None not in (p[key], o[key])]
        p, o = map(median, zip(*values))
        weight[key] = {"median_P": p, "median_O": o, "ratio": round(p / o, 3)}
    validity = {a: sum(r["valid"] for r in steps if r["arm"] == a) for a in "PO"}
    return weight, validity


def test_e73():
    folder = STUDIES / "brief-writer-larger-pool-2026-12-10"
    pe.check_manifest(folder / "FILES.json")
    plan, rows = pe.load_study(folder, "study_arm")
    assert plan["analysis_seed"] == 7302

    def contrast(group, left="P", right="O"):
        return pe.paired_bootstrap(group, "study_arm", left, right,
                                   seed=plan["analysis_seed"], resamples=10000)

    def counts(group):
        return {a: [sum(r["success"] for r in group if r["study_arm"] == a),
                    sum(r["study_arm"] == a for r in group)] for a in plan["arms"]}

    totals = counts(rows)
    tiers = {t: [r for r in rows if r["tier"] == t] for t in {r["tier"] for r in rows}}
    exploratory = {t: contrast(group) for t, group in tiers.items()}
    exploratory["easy-moderate+moderate"] = contrast(tiers["easy-moderate"] + tiers["moderate"])
    contrasts = {f"{a}-{b}": contrast(rows, a, b) for a, b in ("PO", "PN", "ON")}
    low, high = contrasts["P-O"]["ci95"]
    weight, validity = brief_metrics(pe.read_rows(folder / "brief-steps.jsonl"))
    assert {
        "n_tasks": len({r["task_id"] for r in rows}),
        "repeats": sorted({r["rep"] for r in rows}),
        "successes": {a: wins for a, (wins, _) in totals.items()},
        "attempts": {a: n for a, (_, n) in totals.items()},
        "by_tier": {t: counts(group) for t, group in tiers.items()},
        "contrasts": contrasts,
        "q1": {"o_better": high < 0, "pi_noninferior": pe.noninferior(low, .10)},
        "brief_effect_claimed": all(contrasts[k]["ci95"][0] > 0 for k in ("P-N", "O-N")),
        "q2_exploratory_P-O": exploratory,
        "weight_descriptive": weight,
        "brief_validity": validity,
    } == saved(folder)
