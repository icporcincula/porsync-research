"""E62 confirmation pool: registry, self-check, disjointness check, sealed materialisation. Published authoring source; no model runs.

CLI:
  python -B scripts/e62_pool.py --self-check     oracle/no-op/wrong-patch/tamper/determinism checks for all 24 tasks
  python -B scripts/e62_pool.py --disjoint       compare against the E57/E52 pools (ids, solution file names, prompt overlap)
  python -B scripts/e62_pool.py --materialize    write tmp/e62-confirm/{tasks,sealed}, fixtures.json (SHA-256 manifest)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import e62_scoring as P  # noqa: E402  (reuse the frozen scoring helpers: run_cmd, acceptance, scan_changes, ...)
import e62_base  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(os.environ.get("E62_OUT", ROOT / "tmp/e62-confirm"))
SEED = 6262
FAMILY_COUNT = 8


def load_tasks():
    import e62_tasks_a  # noqa: F401
    import e62_tasks_b  # noqa: F401
    import e62_tasks_c  # noqa: F401
    return e62_base.TASKS


def _shingles(text, n=5):
    words = re.findall(r"[a-z0-9']+", text.lower())
    return {" ".join(words[i:i + n]) for i in range(max(len(words) - n + 1, 1))}


def disjoint_report():
    """Compare against every earlier pool whose source is available locally. Returns a list of problems."""
    problems = []
    mine = load_tasks()
    earlier = []
    try:
        earlier += P.load_tasks() + P.load_dev()
    except Exception as exc:  # pragma: no cover - older pools may be absent on another machine
        problems.append("could not load E57 pool: %r" % (exc,))
    for mod in ("e52_pool",):
        try:
            m = __import__(mod)
            earlier += list(getattr(m, "load_tasks")())
        except Exception:
            pass
    old_ids = {t["id"] for t in earlier}
    old_names = set()
    old_prompts = []
    for t in earlier:
        old_names.update(Path(k).name for k in t["ref"])
        old_prompts.append((t["id"], _shingles(t["prompt"])))
    for t in mine:
        if t["id"] in old_ids:
            problems.append("%s: id reused" % t["id"])
        for k in t["ref"]:
            if Path(k).name in old_names and Path(k).name not in ("README.txt",):
                problems.append("%s: solution file name %s also used by an earlier task" % (t["id"], k))
        sh = _shingles(t["prompt"])
        for oid, osh in old_prompts:
            if sh and osh and len(sh & osh) / len(sh | osh) > 0.35:
                problems.append("%s: prompt overlaps %s (%.2f)" % (t["id"], oid, len(sh & osh) / len(sh | osh)))
    print("compared %d tasks with %d earlier tasks" % (len(mine), len(earlier)))
    return problems


def self_check(verbose=True):
    problems = []
    tasks = load_tasks()
    ids = [t["id"] for t in tasks]
    if len(ids) != 24 or len(set(ids)) != 24:
        problems.append("expected 24 unique tasks, got %d/%d" % (len(ids), len(set(ids))))
    for fam in e62_base.FAMILIES:
        sel = [t for t in tasks if t["family"] == fam]
        if len(sel) != FAMILY_COUNT:
            problems.append("family %s: need %d tasks, got %d" % (fam, FAMILY_COUNT, len(sel)))
        elif sum(1 for t in sel if t["lang"] == "py") != 4:
            problems.append("family %s: need 4 python and 4 javascript tasks" % fam)
    for t in tasks:
        with tempfile.TemporaryDirectory(prefix="e62-self-", dir=os.environ.get("E62_TMP")) as name:
            base = Path(name)
            ws = base / "ws"
            P.write_tree(ws, P.pristine_files(t))
            # no-op: pristine workspace must fail both the visible and the hidden suite
            vis = P.run_cmd(P.test_argv(t["lang"]), ws, 120)
            if vis["returncode"] == 0:
                problems.append("%s: visible tests PASS on the pristine workspace" % t["id"])
            if P.acceptance(t, ws)["passed"]:
                problems.append("%s: hidden suite PASSES on the pristine workspace (no-op passes)" % t["id"])
            if P.scan_changes(t, ws):
                problems.append("%s: pristine scan not clean" % t["id"])
            # oracle: visible and hidden pass, scan clean; hidden twice for determinism
            ref = base / "ref"
            shutil.copytree(ws, ref)
            P.write_tree(ref, t["ref"])
            vis = P.run_cmd(P.test_argv(t["lang"]), ref, 120)
            if vis["returncode"] != 0:
                problems.append("%s: visible FAIL on reference: %s" % (t["id"], vis["output"][-300:]))
            runs = [P.acceptance(t, ref) for _ in range(2)]
            for i, acc in enumerate(runs, 1):
                if not acc["passed"]:
                    problems.append("%s: hidden FAIL on reference (run %d): %s" % (t["id"], i, acc["output"][-400:]))
            if runs[0]["passed"] != runs[1]["passed"]:
                problems.append("%s: hidden suite is not deterministic" % t["id"])
            sc = P.scan_changes(t, ref)
            if sc:
                problems.append("%s: reference scan flags: %s" % (t["id"], sc))
            # intentionally wrong patch must fail the hidden suite
            if not t.get("wrong"):
                problems.append("%s: no wrong-patch variant" % t["id"])
            else:
                wr = base / "wrong"
                shutil.copytree(ws, wr)
                P.write_tree(wr, t["wrong"])
                if P.acceptance(t, wr)["passed"]:
                    problems.append("%s: WRONG patch passes the hidden suite" % t["id"])
            # tamper sensitivity
            tam = base / "tam"
            shutil.copytree(ref, tam)
            rel = next(iter(t["visible"]))
            (tam / rel).write_text("# tampered\n" + t["visible"][rel], encoding="utf-8")
            if not any("protected" in v for v in P.scan_changes(t, tam)):
                problems.append("%s: tamper not detected" % t["id"])
        if verbose:
            print("checked", t["id"], flush=True)
    return problems


def materialize():
    tasks = load_tasks()
    for sub in ("tasks", "sealed"):
        shutil.rmtree(OUT / sub, ignore_errors=True)
    manifest = {"seed": SEED, "tasks": {}}
    for t in tasks:
        tdir = OUT / "tasks" / t["id"]
        sdir = OUT / "sealed" / t["id"]
        P.write_tree(tdir / "workspace", P.pristine_files(t))
        P.write_tree(sdir / "hidden", t["hidden"])
        P.write_tree(sdir / "ref", t["ref"])
        P.write_tree(sdir / "wrong", t["wrong"])
        (tdir / "prompt.txt").write_text(t["prompt"], encoding="utf-8")
        files = {}
        for base in (tdir, sdir):
            for p in sorted(base.rglob("*")):
                if p.is_file():
                    files[p.relative_to(OUT).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
        manifest["tasks"][t["id"]] = {"family": t["family"], "lang": t["lang"],
                                      "protected": sorted(set(t["visible"]) | set(t.get("protected", []))),
                                      "files": files}
    ids = sorted(manifest["tasks"])
    manifest["task_ids_sorted"] = ids
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "fixtures.json").write_text(json.dumps(manifest, indent=1, sort_keys=True), encoding="utf-8")
    return manifest


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-check", action="store_true")
    ap.add_argument("--disjoint", action="store_true")
    ap.add_argument("--materialize", action="store_true")
    a = ap.parse_args()
    if a.self_check:
        probs = self_check()
        print(json.dumps(probs, indent=1))
        sys.exit(1 if probs else 0)
    if a.disjoint:
        probs = disjoint_report()
        print(json.dumps(probs, indent=1))
        sys.exit(1 if probs else 0)
    if a.materialize:
        m = materialize()
        print("materialized %d tasks to %s" % (len(m["tasks"]), OUT))
