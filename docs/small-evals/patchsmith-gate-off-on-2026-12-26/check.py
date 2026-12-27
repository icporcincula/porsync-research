"""Offline: rebuild the analysis inputs from results.json, rerun the frozen analysis and compare. No model calls."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import tempfile

import analyze

D = Path(__file__).parent
r = json.loads((D / "results.json").read_bytes())
for name, h in r["released_unchanged_sha256"].items():
    assert hashlib.sha256((D / name).read_bytes()).hexdigest() == h, name
a = r["attempts"]
assert len(a) == 240 and [x["n"] for x in a] == list(range(240))
for x in a:
    s = x["score"]
    assert s["accepted"] == x["accepted"] and (x["accepted"] or not s["passed"])
    assert s["passed"] == (x["accepted"] and all(s.get(k) for k in ("applies", "scope", "visible", "hidden")))
with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    unit = lambda x: dict(x, unit=str(x["n"]))
    (t / "a").write_text("\n".join(json.dumps(unit(x)) for x in a), "utf8")
    (t / "s").write_text("\n".join(json.dumps(dict(x["score"], unit=str(x["n"]))) for x in a), "utf8")
    (t / "m").write_text(json.dumps(dict(tasks=[dict(id=i) for i in range(r["tasks"])], repeats=r["repeats"], arms=r["arms"], sha256=r["manifest_sha256"])), "utf8")
    (t / "p").write_text(json.dumps(r["tasks_on_previously_used_topics"]), "utf8")
    with contextlib.redirect_stdout(io.StringIO()):
        analyze.main(*(str(t / x) for x in "asmp"), str(t / "out"))
    got = json.loads((t / "out").read_text("utf8"))
assert got == json.loads((D / "analysis.json").read_bytes()), "analysis differs"
for arm, v in got["arms"].items():
    print(arm, "| handed over", v["accepted"], "| correct", v["correct"], "| wrong", v["false_accepted"])
print("Frozen analysis reproduced:", got["decision"])
