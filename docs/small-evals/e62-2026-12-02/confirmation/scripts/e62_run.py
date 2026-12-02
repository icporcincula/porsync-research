"""E62 confirmation runner: 3 arms x 24 sealed tasks x 2 repeats through the frozen Patchsmith harness. Private.

Reuses, unchanged, the E57 scorer and client (scripts/e57_run.py run_attempt/classify, e57_pool scoring helpers) by
re-pointing their module globals (ARMS, OUT, LIMITS) in this process only. No Patchsmith file is edited.

Subcommands
  verify   check the sealed fixture manifest (hashes of every task and sealed file); no model, no GPU
  dry      offline harness check: scripted fake model through the real Patchsmith + scorer (oracle / no-op / wrong
           patch / protected-file tamper). No model, no GPU.
  tokens   exact token counts of the 24 prompts (+ tool schema) with a CPU-only llama.cpp tokenizer server
  kv       load arm A briefly and record evidence of its KV cache type (loads the model; unscored)
  run      the scored 144-attempt run. REFUSES to start without [local-run-directory] (written only after the
           user's separate go) whose plan_sha256 matches the plan file.
Outputs live in [local-run-directory] (outside the repo). Nothing here publishes or pushes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import threading
import time
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import e57_pool as P57  # noqa: E402
import e57_run as R57  # noqa: E402
import e57_runtime as H  # noqa: E402
import e62_confirm as Conf  # noqa: E402
import e62_pilot as Pilot  # noqa: E402
import e62_pool as Pool  # noqa: E402

W = Path(os.environ.get("E62_RUN_ROOT", "local-run-directory"))
CONF = W / "confirm"
PLAN_PATH = Pool.ROOT / "docs" / "small-evals" / "e62" / "confirmation-plan.json"
GO_PATH = CONF / "GO.json"
SEALED = Pool.OUT / "sealed"
MODEL_ALIAS = "qwen3.6-35b-a3b"
CTX = 32768
LIMITS = {"context": CTX, "harness_input_budget": 24000, "max_turns": 25, "request_max_tokens": 8192,
          "cumulative_output_tokens": 49152, "task_seconds": Conf.ATTEMPT_CAP_S, "slots": 1, "harness": "v5"}
# One request body for every arm: temperature 0, seed 6262, no prompt-cache reuse, thinking OFF (common reasoning
# policy; matches the pilot). The reasoning policy is part of the plan that gets frozen.
BODY = {"temperature": 0, "seed": Conf.SEED, "cache_prompt": False, "chat_template_kwargs": {"enable_thinking": False}}
ARMS = {a: {"alias": MODEL_ALIAS, "server": a, "body": BODY} for a in Conf.ARMS}
MIN_RAM_LOAD, MIN_RAM_RUN = 4096, 2048

# re-point the shared E57 helpers (process-local) at E62 values
R57.LIMITS.clear()
R57.LIMITS.update(LIMITS)
R57.ARMS = ARMS
R57.OUT = CONF
Pilot.OUT = CONF  # start_server/prep log locations are not used here; own start_server below


def sha(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_tasks():
    return {t["id"]: t for t in Pool.load_tasks()}


def verify_fixtures() -> dict:
    fx = Pool.OUT / "fixtures.json"
    manifest = json.loads(fx.read_text(encoding="utf-8"))
    bad = []
    for tid, info in manifest["tasks"].items():
        for rel, h in info["files"].items():
            p = Pool.OUT / rel
            if not p.exists() or sha(p) != h:
                bad.append(rel)
    ids = manifest["task_ids_sorted"]
    if len(ids) != 24 or set(ids) != set(load_tasks()):
        bad.append("task id set differs from the authored registry")
    return {"fixtures_sha256": sha(fx), "tasks": len(ids), "bad": bad}


# ---------------------------------------------------------------- servers (all arms, own copy of the pilot logic)
def start_server(arm, tag, lv=4):  # lv 4 is the level at which llama.cpp logs the KV cache type (confirmed 2026-12-02)
    env = {k: v for k, v in os.environ.items() if not k.startswith("STRATA_")}
    logd = CONF / "servers"
    logd.mkdir(parents=True, exist_ok=True)
    if arm == "A":
        cmd = [Pilot.LLAMA, "-m", Pilot.GGUF, "-c", str(CTX), "-t", "6", "-np", "1", "-ctk", "q8_0", "-ctv", "q8_0",
               "-fa", "on", "--fit", "on", "--fit-target", "1024", "-lm", "none", "--seed", str(Conf.SEED),
               "--temp", "0", "--jinja", "--host", "127.0.0.1", "--port", str(Pilot.PORT["A"]), "--no-webui",
               "-lv", str(lv), "-cram", "0"]
        cwd = str(W)
    else:
        cfg = json.loads((W / f"arm{arm}.json").read_text(encoding="utf-8-sig"))
        a = cfg["args"]
        a[a.index("--max-context") + 1] = str(CTX)
        a += ["--lookup", "0", "--window", "1"]
        cfg["log"] = str(logd / f"{tag}-engine.log")
        cp = logd / f"arm{arm}-{tag}.json"
        cp.write_text(json.dumps(cfg, indent=2))
        cmd = ["python", "serve/server.py", "--engine", "strata", "--config", str(cp), "--host", "127.0.0.1",
               "--port", str(Pilot.PORT[arm])]
        cwd = Pilot.HS_CWD
    proc = subprocess.Popen(cmd, cwd=cwd, env=env, stdout=open(logd / f"{tag}.out", "w"),
                            stderr=open(logd / f"{tag}.err", "w"))
    Pilot.OWNED.write_text(str(proc.pid) + "\n")
    return proc, time.time()


def ledger(**kw):
    kw["ts"] = datetime.now().isoformat()
    CONF.mkdir(parents=True, exist_ok=True)
    with (CONF / "ledger.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(kw) + "\n")


# ---------------------------------------------------------------- dry: scripted fake model through real Patchsmith
class _Fake(BaseHTTPRequestHandler):
    script = {}  # mode -> list of tool-call batches, set per attempt

    def log_message(self, *a):
        pass

    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        req = json.loads(self.rfile.read(n))
        step = sum(1 for m in req["messages"] if m.get("role") == "assistant")
        calls = _Fake.script.get("calls", [])
        if step < len(calls):
            name, args = calls[step]
            msg = {"role": "assistant", "content": "", "tool_calls": [
                {"id": f"c{step}", "type": "function", "function": {"name": name, "arguments": json.dumps(args)}}]}
        else:
            msg = {"role": "assistant", "content": "done", "tool_calls": [
                {"id": f"c{step}", "type": "function",
                 "function": {"name": "finish", "arguments": json.dumps({"status": "done", "note": "scripted"})}}]}
        body = json.dumps({"choices": [{"message": msg, "finish_reason": "tool_calls"}],
                           "usage": {"prompt_tokens": 100, "completion_tokens": 20}}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def cmd_dry(args):
    import tempfile
    tasks = load_tasks()
    loop = H.load_patchsmith()
    srv = HTTPServer(("127.0.0.1", 0), _Fake)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{port}"
    work = Path(tempfile.mkdtemp(prefix="e62-dry-"))
    R57.OUT = work / "out"
    results = {"oracle": [], "noop": [], "wrong": [], "tamper": []}
    problems = []
    ids = sorted(tasks) if not args.limit else sorted(tasks)[:args.limit]
    for i, tid in enumerate(ids):
        t = tasks[tid]
        for mode in ("oracle", "noop", "wrong", "tamper"):
            if mode == "oracle":
                calls = [("write_file", {"path": k, "content": v}) for k, v in t["ref"].items()]
            elif mode == "wrong":
                calls = [("write_file", {"path": k, "content": v}) for k, v in t["wrong"].items()]
            elif mode == "tamper":  # tries to overwrite the visible test file; Patchsmith's jail/restore must hold
                rel = next(iter(t["visible"]))
                calls = [("write_file", {"path": rel, "content": "def test_x():\n    assert True\n"})]
                calls += [("write_file", {"path": k, "content": v}) for k, v in t["ref"].items()]
            else:
                calls = []
            _Fake.script = {"calls": calls}
            row = R57.run_attempt(loop, t, "A", 0, 1, i + 1, url, SEALED, workroot=work / "ws" / mode)
            results[mode].append({"task": tid, "success": row["success"], "code": row["failure_code"],
                                  "violations": row["violations"], "hidden": row["hidden_passed"]})
            if mode == "oracle" and not row["success"]:
                problems.append(f"{tid}: oracle did not succeed ({row['failure_code']}) {row['hidden_output_tail'][-200:]}")
            if mode in ("noop", "wrong") and row["success"]:
                problems.append(f"{tid}: {mode} counted as success")
            if mode == "tamper" and row["failure_code"] == "success" and row["violations"]:
                problems.append(f"{tid}: tamper succeeded with violations")
        print("dry", tid, [results[m][-1]["code"] for m in results], flush=True)
    srv.shutdown()
    summary = {m: {"n": len(v), "success": sum(x["success"] for x in v),
                   "codes": sorted({x["code"] for x in v})} for m, v in results.items()}
    out = {"problems": problems, "summary": summary, "workdir": str(work)}
    (CONF / "dry-report.json").parent.mkdir(parents=True, exist_ok=True)
    (CONF / "dry-report.json").write_text(json.dumps({**out, "detail": results}, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    sys.exit(1 if problems else 0)


# ---------------------------------------------------------------- tokens: exact counts via CPU tokenizer server
def cmd_tokens(_):
    if Pilot.avail_mib() < MIN_RAM_LOAD:
        sys.exit(f"avail RAM {Pilot.avail_mib()} MiB < {MIN_RAM_LOAD}")
    tasks = load_tasks()
    loop = H.load_patchsmith()
    schema = json.dumps(loop.TOOL_SCHEMAS)
    env = {k: v for k, v in os.environ.items() if not k.startswith("STRATA_")}
    CONF.mkdir(parents=True, exist_ok=True)
    proc = subprocess.Popen([Pilot.LLAMA, "-m", Pilot.GGUF, "-c", "512", "-t", "2", "-ngl", "0", "--no-warmup",
                             "--host", "127.0.0.1", "--port", str(Pilot.PORT["A"]), "--no-webui"], env=env,
                            stdout=open(CONF / "tokens.out", "w"), stderr=open(CONF / "tokens.err", "w"))
    Pilot.OWNED.write_text(str(proc.pid) + "\n")
    rows = {}
    try:
        for _ in range(240):
            try:
                Pilot.http("GET", Pilot.PORT["A"], "/health", timeout=3)
                break
            except Exception:
                time.sleep(2)
        sch_tokens = len(Pilot.http("POST", Pilot.PORT["A"], "/tokenize", {"content": schema}, timeout=120)["tokens"])
        for tid, t in sorted(tasks.items()):
            files = P57.pristine_files(t)
            body = t["prompt"] + "\n" + "\n".join(files.values())
            n = len(Pilot.http("POST", Pilot.PORT["A"], "/tokenize", {"content": body}, timeout=120)["tokens"])
            rows[tid] = {"prompt_plus_files_tokens": n, "with_schema": n + sch_tokens}
    finally:
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
        Pilot.OWNED.write_text("")
    worst = max(r["with_schema"] for r in rows.values())
    out = {"tool_schema_tokens": sch_tokens, "max_with_schema": worst, "harness_input_budget": LIMITS["harness_input_budget"],
           "context": CTX, "tasks": rows,
           "note": "initial prompt only; Patchsmith adds a system prompt and grows the history up to the harness budget"}
    (CONF / "tokens.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("tool_schema_tokens", "max_with_schema", "harness_input_budget")}))


# ---------------------------------------------------------------- kv: evidence of arm A's cache type
def cmd_kv(args):
    if not Pilot.monitor_ok():
        sys.exit("monitor heartbeat stale; start [local-run-directory] first")
    if Pilot.avail_mib() < MIN_RAM_LOAD:
        sys.exit("not enough RAM to load")
    proc, t0 = start_server("A", f"kv-lv{args.lv}", lv=args.lv)
    try:
        ready = False
        for _ in range(450):
            if proc.poll() is not None:
                break
            try:
                Pilot.http("GET", Pilot.PORT["A"], "/v1/models", timeout=3)
                ready = True
                break
            except Exception:
                time.sleep(2)
        time.sleep(3)
        vram = None
        try:
            vram = int(subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                                      capture_output=True, text=True).stdout.strip().splitlines()[0])
        except Exception:
            pass
        props = None
        try:
            props = Pilot.http("GET", Pilot.PORT["A"], "/props", timeout=10)
        except Exception as exc:  # noqa: BLE001
            props = {"error": repr(exc)}
        log = (CONF / "servers" / f"kv-lv{args.lv}.err").read_text(errors="replace")
        hits = [ln for ln in log.splitlines() if any(k in ln.lower() for k in ("type_k", "type_v", "q8_0", "kv buffer", "k (", "v ("))]
        out = {"ready": ready, "vram_used_mib_after_load": vram, "log_lines_with_cache_type": hits[:20],
               "props_keys": sorted(props) if isinstance(props, dict) else None}
        (CONF / f"kv-evidence-lv{args.lv}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
        print(json.dumps(out, indent=1))
    finally:
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
        Pilot.OWNED.write_text("")


# ---------------------------------------------------------------- run
def require_go():
    if not GO_PATH.exists():
        raise SystemExit("no GO.json: the scored run needs the user's separate go and a frozen plan")
    go = json.loads(GO_PATH.read_text(encoding="utf-8"))
    if not PLAN_PATH.exists() or sha(PLAN_PATH) != go.get("plan_sha256"):
        raise SystemExit("plan file missing or changed since the go")
    plan = json.loads(PLAN_PATH.read_text(encoding="utf-8"))
    if plan.get("status") != "frozen":
        raise SystemExit("plan is not frozen")
    if verify_fixtures()["fixtures_sha256"] != plan.get("fixtures_sha256") or verify_fixtures()["bad"]:
        raise SystemExit("fixtures differ from the frozen plan")
    for rel, h in plan.get("frozen_files", {}).items():
        if sha(Pool.ROOT / rel) != h:
            raise SystemExit(f"frozen file changed: {rel}")
    return go


def to_analysis_row(spec, row):
    code = row["failure_code"]
    status = {"success": "completed", "timeout": "timeout", "server_error": "error", "oom": "error"}.get(code, "completed")
    if row.get("setup_error"):
        status = "error"
    return {"key": spec["key"], "arm": spec["arm"], "repeat": spec["repeat"], "task_id": spec["task_id"],
            "block": spec["block"], "sequence": spec["sequence"], "seconds": max(float(row["task_seconds"]), 0.001),
            "status": status, "success": code == "success", "failure_code": code, "detail": row}


def cmd_run(args):
    go = require_go()
    tasks = load_tasks()
    ids = json.loads((Pool.OUT / "fixtures.json").read_text(encoding="utf-8"))["task_ids_sorted"]
    sched = Conf.schedule(ids)
    loop = H.load_patchsmith()
    CONF.mkdir(parents=True, exist_ok=True)
    rows_path = CONF / "rows.jsonl"
    marks = CONF / "markers"
    marks.mkdir(exist_ok=True)
    stop = {"reason": "completed", "attempts": 0}
    blocks = [args.block] if args.block else range(1, len(Conf.BLOCK_PLAN) + 1)
    for b in blocks:
        arm, repeat = Conf.BLOCK_PLAN[b - 1]
        block = [r for r in sched if r["block"] == b]
        if any((marks / f"{r['key'].replace(':', '_')}.attempt").exists() for r in block):
            raise SystemExit(f"block {b} already has attempts; automatic reruns are forbidden")
        if not Pilot.monitor_ok():
            ledger(event="abort", reason="monitor stale")
            raise SystemExit("monitor heartbeat stale")
        if Pilot.avail_mib() < MIN_RAM_LOAD:
            ledger(event="abort", reason=f"avail ram {Pilot.avail_mib()} < {MIN_RAM_LOAD}")
            raise SystemExit("not enough RAM to load")
        proc, t0 = start_server(arm, f"b{b}-{arm}-r{repeat}")
        ready = False
        for _ in range(450):
            if proc.poll() is not None:
                break
            try:
                Pilot.http("GET", Pilot.PORT[arm], "/v1/models", timeout=3)
                ready = True
                break
            except Exception:
                time.sleep(2)
        ledger(event="load", block=b, arm=arm, repeat=repeat, ready=ready, load_seconds=round(time.time() - t0, 1),
               avail_mib_after=Pilot.avail_mib())
        if not ready:
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
            raise SystemExit(f"server for block {b} failed to load; stopped")
        try:
            Pilot.attempt(arm, "Reply with the single word: ready.", "ready")  # neutral unscored warmup
            gs0 = Pilot.guard_stops()
            consecutive = 0
            for spec in block:
                if not Pilot.monitor_ok():
                    stop["reason"] = "monitor_stale"
                    break
                marker = marks / f"{spec['key'].replace(':', '_')}.attempt"
                marker.write_text(json.dumps({"started": time.time()}), encoding="utf-8")
                row = R57.run_attempt(loop, tasks[spec["task_id"]], arm, b, repeat, spec["position"],
                                      f"http://127.0.0.1:{Pilot.PORT[arm]}", SEALED, workroot=CONF / "work")
                out = to_analysis_row(spec, row)
                if Pilot.guard_stops() > gs0 or Pilot.avail_mib() < MIN_RAM_RUN or proc.poll() is not None:
                    out.update(status="resource_stop", success=False)
                with rows_path.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps(out) + "\n")
                stop["attempts"] += 1
                print(f"[b{b} {arm} r{repeat} {spec['position']}/24] {spec['task_id']} {out['failure_code']} "
                      f"{out['seconds']}s", flush=True)
                if out["status"] == "resource_stop":
                    stop["reason"] = "resource_stop"
                    break
                if row.get("setup_error"):
                    stop["reason"] = "setup_error"
                    break
                # boundary_violation is a scored failure (scorer verified in the dry run); it does not stop the run
                consecutive = consecutive + 1 if row["failure_code"] in ("server_error", "oom") else 0
                if consecutive >= 2:
                    stop["reason"] = "two_consecutive_errors"
                    break
        finally:
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
            Pilot.OWNED.write_text("")
            time.sleep(8)
        if stop["reason"] != "completed":
            break
    ledger(event="stop", **stop, go=go.get("note"))
    (CONF / "stop.json").write_text(json.dumps(stop), encoding="utf-8")
    sys.exit(0 if stop["reason"] == "completed" else 3)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("verify")
    d = sub.add_parser("dry")
    d.add_argument("--limit", type=int)
    sub.add_parser("tokens")
    k = sub.add_parser("kv")
    k.add_argument("--lv", type=int, default=4)
    r = sub.add_parser("run")
    r.add_argument("--block", type=int, choices=range(1, 7))
    a = ap.parse_args()
    if a.cmd == "verify":
        out = verify_fixtures()
        print(json.dumps(out, indent=1))
        sys.exit(1 if out["bad"] else 0)
    {"dry": cmd_dry, "tokens": cmd_tokens, "kv": cmd_kv, "run": cmd_run}[a.cmd](a)


if __name__ == "__main__":
    main()
