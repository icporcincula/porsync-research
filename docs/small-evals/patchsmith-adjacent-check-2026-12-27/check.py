"""Recount the report from results.json. python -B check.py"""
import collections, json
from pathlib import Path
d = json.loads((Path(__file__).resolve().parent / "results.json").read_text("utf8"))
P = d["nine_patches"]; rep = [r for r in P if r["reproducer"] == "pass"]; hit = [r for r in rep if r["adjacent"] != "pass"]
u = lambda x: len({r["patch_sha256"] for r in x})
assert (len(P), u(P), len(rep), u(rep), len(hit), u(hit), len({r["case"] for r in hit})) == (27, 23, 26, 22, 3, 1, 1)
assert all(r["agrees_with_ledger"] and r["hidden"] == "fail" for r in P)
rest = [r for r in rep if r["case"] not in d["doubtful_labels"]]; assert len(rest) == 20 and u(rest) == 17
C = d["nine_controls"]; assert all(r["stable"] for r in C) and sum(r["outcome"] == "pass" for r in C if r["check"] == "adjacent" and r["revision"] == "upstream_fix") == 9
K = collections.defaultdict(dict)
for r in d["fresh_checks"]: assert r["stable"]; K[r["case"]][r["revision"], r["check"]] = r["outcome"]
fixed = {k: {c for c in K if K[c]["fixed", k] == "pass"} for k in ("reproducer", "adjacent")}
valid = {c for c in fixed["reproducer"] if K[c]["buggy", "reproducer"] == "fail"}; both = valid & fixed["adjacent"]
assert (len(K), len(fixed["reproducer"]), len(valid), len(fixed["adjacent"]), len(both)) == (18, 14, 13, 16, 12)
for name, want in (("fresh", (116, 3, 0, 23, 5)), ("nine", (131, 9, 0, 10, 0))):
    V = [r for r in d["variants"] if r["set"] == name and (name == "nine" or r["case"] in both)]; a = [r for r in V if "hidden" in r]
    w = [r for r in a if r["hidden"] != "pass"]; g = [r for r in a if r["hidden"] == "pass"]
    assert (len(V), len(w), sum(r["adjacent"] != "pass" for r in w), len(g), sum(r["adjacent"] != "pass" for r in g)) == want
print("nine: 3 of 26 attempts, 1 of 22 distinct patches, 1 of 9 bugs caught\nfresh: 13 of 18 reproducers valid, 12 bugs with two valid checks\nmechanical versions: 0 of 3 and 0 of 9 caught\nall counts in README.md hold")
