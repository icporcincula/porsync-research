"""Offline analysis of the Qwen4 35B A3B versus Gemma 4 E4B LiveCodeBench v6 faceoff.

usage: python faceoff_analysis.py [faceoff_rows.csv]
Standard library only. Reads one row per test6 problem (row ids as in verdicts.csv) and prints the scores,
paired counts and generation summaries available in the CSV. No network, no model, no judge.
"""
import csv, math, statistics, sys

A, B = "gemma_e4b", "qwen4_35b"
rows = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else "faceoff_rows.csv", encoding="utf-8")))
assert len(rows) == 175 and [int(r["row_id"]) for r in rows] == list(range(1, 176))
DIFFS = ["easy", "medium", "hard"]
n = {d: sum(r["difficulty"] == d for r in rows) for d in DIFFS}


def p(r, m):
    return int(r[f"{m}_pass"])


print("Passes by difficulty")
print(f"{'model':<10} " + " ".join(f"{d:>9}" for d in DIFFS) + f" {'total':>9}")
for m in (A, B):
    c = [sum(p(r, m) for r in rows if r["difficulty"] == d) for d in DIFFS]
    print(f"{m:<10} " + " ".join(f"{x:>4}/{n[d]:<4}" for x, d in zip(c, DIFFS)) + f" {sum(c):>5}/175")

print("\nOverlap (Gemma only / both / Qwen only / neither / either)")
for d in DIFFS + ["all"]:
    sub = [r for r in rows if d == "all" or r["difficulty"] == d]
    go = sum(p(r, A) and not p(r, B) for r in sub); bo = sum(p(r, A) and p(r, B) for r in sub)
    qo = sum(p(r, B) and not p(r, A) for r in sub); ne = sum(not p(r, A) and not p(r, B) for r in sub)
    print(f"{d:<7} {go:>3} {bo:>3} {qo:>3} {ne:>3}  either {go + bo + qo}/{len(sub)}")
    if d == "all":
        k, m_ = min(go, qo), go + qo  # exact two-sided McNemar (binomial on discordant pairs)
        pv = min(1.0, 2 * sum(math.comb(m_, i) for i in range(k + 1)) / 2 ** m_) if m_ else 1.0
        print(f"exact McNemar on {m_} discordant problems: two-sided p = {pv:.3f}")

print("\nGeneration outcomes")
for m in (A, B):
    fin = {}
    for r in rows:
        fin[r[f"{m}_finish"]] = fin.get(r[f"{m}_finish"], 0) + 1
    nocode = sum(1 for r in rows if r[f"{m}_has_code"] == "0")
    cap_pass = sum(1 for r in rows if r[f"{m}_finish"] == "length" and p(r, m))
    wall = sum(float(r[f"{m}_wall_s"]) for r in rows)
    tps = [float(r[f"{m}_decode_tps"]) for r in rows if float(r[f"{m}_decode_tps"]) > 0]
    ctok = [int(r[f"{m}_completion_tokens"]) for r in rows]
    print(f"{m}: finish {dict(sorted(fin.items()))}, no code {nocode}, passes among capped {cap_pass}, "
          f"generation wall {wall / 3600:.2f} h, median decode {statistics.median(tps):.1f} tok/s "
          f"(rows with timing {len(tps)}), median completion tokens {statistics.median(ctok):.0f}, "
          f"total completion tokens {sum(ctok)}")

hard_misses = [r for r in rows if r["difficulty"] == "hard" and not p(r, B)]
capped = sum(r[f"{B}_finish"] == "length" for r in hard_misses)
print(f"Qwen hard misses: {capped}/{len(hard_misses)} capped, {len(hard_misses) - capped} stopped earlier")
