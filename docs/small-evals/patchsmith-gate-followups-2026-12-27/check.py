"""Offline: rebuild the analysis inputs from results.json, rerun the frozen analyses and compare. No model calls."""
import hashlib
import json
from pathlib import Path
import tempfile

D = Path(__file__).resolve().parent
r = json.loads((D / "results.json").read_bytes())
for name, h in r["released_sha256"].items():
    assert hashlib.sha256((D / name).read_bytes()).hexdigest() == h, name
source = (D / "analyze.py").read_text("utf8")
private = 'open("prior-topics.json")'
assert source.count(private) == 1
with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    (t / "prior.json").write_text(json.dumps(r["tasks_on_previously_used_topics"]), "utf8")
    (t / "schedule.json").write_text(json.dumps({p: [None] * len(v) for p, v in r["parts"].items()}), "utf8")
    bench = t / "x/tmp/ps-trusted-recovery/bench-v1"
    bench.mkdir(parents=True)
    (bench / "analyze.py").write_bytes((D / "analyze_real_repos.py").read_bytes())
    for p, rows in r["parts"].items():
        for x in rows:
            assert x["score"]["accepted"] == x["accepted"] and (x["accepted"] or not x["score"]["passed"])
        (t / f"attempts-{p}.jsonl").write_text("\n".join(json.dumps(x) for x in rows), "utf8")
        (t / f"scores-{p}.jsonl").write_text("\n".join(json.dumps(dict(x["score"], unit=x["unit"])) for x in rows), "utf8")
    space = dict(__name__="frozen_copy", __file__=str(t / "analyze.py"))
    exec(compile(source.replace(private, f"open({str(t / 'prior.json')!r})"), "analyze.py", "exec"), space)
    for p in "abc":
        got = json.loads(json.dumps(space["part_" + p]()))
        assert got == json.loads((D / f"analysis-{p}.json").read_bytes()), "analysis differs: " + p
        for arm, v in (got["arms"] if p != "b" else dict(got["affected"], saved_overlong=got["saved_overlong"])).items():
            if "accepted" in v:
                print(p, arm, "| runs", v["runs"], "| handed over", v["accepted"], "| correct", v["correct"], "| wrong", v["wrong"])
print("All three frozen analyses reproduced.")
