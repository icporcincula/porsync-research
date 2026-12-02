"""E62 development pilot runner (stage 2). Local only; talks to servers it launches on 127.0.0.1.

Subcommands:  prep  -> build and seal the synthetic retrieval probes (tokenizer only)
              run   -> run the 108 scheduled attempts, arm-blocked within each context cell
Machine paths generalized for publication. Method reference only; do not run without an isolated runtime, configurations and resource monitor.
"""
import argparse
import ctypes
import hashlib
import json
import os
import random
import socket
import subprocess
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import e62_offline  # noqa: E402

W = Path("/REPLACE_WITH_ISOLATED_E62_WORKDIR")
OUT = W / "pilot"
GGUF = str(W / "models" / "Qwen3.6-35B-A3B-Q4_K_M.gguf")
LLAMA = str(W / "build-llama" / "bin" / "llama-server.exe")
HS_CWD = str(W / "src" / "HyperStrata")
PORT = {"A": 8096, "B": 8095, "C": 8097}
FRACTIONS = [0.08, 0.25, 0.42, 0.58, 0.75, 0.92]
CELL_ARM_ORDER = {"short": "ABC", "medium": "BCA", "long": "CAB"}  # rotated across cells
SEED = 6262
CAP_S = 300
MAX_TOK = 512
MONITOR_CSV = W / "logs" / "monitor.csv"
HEARTBEAT = W / "logs" / "monitor.heartbeat"
OWNED = W / "owned_pids.txt"


def avail_mib():
    class MS(ctypes.Structure):
        _fields_ = [("l", ctypes.c_ulong), ("load", ctypes.c_ulong), ("tp", ctypes.c_ulonglong),
                    ("ap", ctypes.c_ulonglong), ("tpf", ctypes.c_ulonglong), ("apf", ctypes.c_ulonglong),
                    ("tv", ctypes.c_ulonglong), ("av", ctypes.c_ulonglong), ("ae", ctypes.c_ulonglong)]
    m = MS()
    m.l = ctypes.sizeof(m)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.ap // (1 << 20)


def http(method, port, path, body=None, timeout=30):
    req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", method=method,
                                 data=None if body is None else json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


# ---------------------------------------------------------------- probes
def make_prompt(cell_id, probe_idx, n_lines):
    rng = random.Random(f"{SEED}:{cell_id}:corpus")
    lines = []
    for i in range(n_lines):
        code = "".join(rng.choice("abcdefghjkmnpqrstuvwxyz23456789") for _ in range(8))
        lines.append(f"Record R-{i:06d}: access code {code}.")
    target = int(FRACTIONS[probe_idx] * (n_lines - 1))
    qrng = random.Random(f"{SEED}:{cell_id}:{probe_idx}:q")
    # same corpus for every probe in a cell, different asked record
    asked = lines[target]
    rid = asked.split(":")[0].replace("Record ", "")
    code = asked.rsplit(" ", 1)[1].rstrip(".")
    text = ("Below is a registry of records. Read it, then answer the question at the end.\n\n"
            + "\n".join(lines)
            + f"\n\nQuestion: what is the access code of record {rid}? Reply with only the code.")
    del qrng
    return text, code, rid


def tokenize_count(text):
    return len(http("POST", PORT["A"], "/tokenize", {"content": text}, timeout=600)["tokens"])


def cmd_prep(_):
    OUT.mkdir(exist_ok=True)
    seal = OUT / "probes.json"
    if seal.exists():
        sys.exit("probes.json already sealed; refusing to overwrite")
    plan = json.loads(e62_offline.PLAN.read_text(encoding="utf-8"))
    env = {k: v for k, v in os.environ.items() if not k.startswith("STRATA_")}
    proc = subprocess.Popen([LLAMA, "-m", GGUF, "-c", "512", "-t", "2", "-ngl", "0", "--no-warmup", "--host",
                             "127.0.0.1", "--port", str(PORT["A"]), "--no-webui"], env=env,
                            stdout=open(OUT / "prep-tokenizer.out", "w"), stderr=open(OUT / "prep-tokenizer.err", "w"))
    try:
        for _ in range(240):
            try:
                http("GET", PORT["A"], "/health", timeout=3)
                break
            except Exception:
                time.sleep(2)
        sealed = {"seed": SEED, "fractions": FRACTIONS, "cells": {}}
        for cell in plan["development"]["cells"]:
            target = cell["target_input_tokens"]
            n = target // 14
            for _ in range(6):
                text, _, _ = make_prompt(cell["id"], 0, n)
                tok = tokenize_count(text)
                if abs(tok - target) / target <= 0.005:
                    break
                n = max(10, int(n * target / tok))
            probes = []
            for p in range(6):
                text, code, rid = make_prompt(cell["id"], p, n)
                probes.append({"probe": f"p{p + 1:02d}", "record": rid, "answer": code, "prompt": text,
                               "sha256": hashlib.sha256(text.encode()).hexdigest(), "tokens_llama": tokenize_count(text)})
            sealed["cells"][cell["id"]] = {"context_tokens": cell["context_tokens"], "target": target,
                                           "lines": n, "probes": probes}
            print(cell["id"], "lines", n, "tokens", probes[0]["tokens_llama"], "target", target)
        seal.write_text(json.dumps(sealed, indent=1), encoding="utf-8")
        print("sealed", seal)
    finally:
        proc.kill()


# ---------------------------------------------------------------- servers
def descendants(pid):
    ps = ("Get-CimInstance Win32_Process | Select ProcessId,ParentProcessId | ConvertTo-Json -Compress")
    rows = json.loads(subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True,
                                     text=True).stdout)
    kids, todo = {pid}, [pid]
    while todo:
        cur = todo.pop()
        for r in rows:
            if r["ParentProcessId"] == cur and r["ProcessId"] not in kids:
                kids.add(r["ProcessId"])
                todo.append(r["ProcessId"])
    return kids


def start_server(arm, ctx, tag):
    env = {k: v for k, v in os.environ.items() if not k.startswith("STRATA_")}
    logd = OUT / "logs"
    logd.mkdir(exist_ok=True)
    if arm == "A":
        cmd = [LLAMA, "-m", GGUF, "-c", str(ctx), "-t", "6", "-np", "1", "-ctk", "q8_0", "-ctv", "q8_0", "-fa", "on",
               "--fit", "on", "--fit-target", "1024", "-lm", "none", "--seed", str(SEED), "--temp", "0", "--jinja",
               "--host", "127.0.0.1", "--port", str(PORT["A"]), "--no-webui", "-lv", "3", "-cram", "0"]
        cwd = str(W)
    else:
        cfg = json.loads((W / f"arm{arm}.json").read_text(encoding="utf-8-sig"))
        a = cfg["args"]
        a[a.index("--max-context") + 1] = str(ctx)
        a += ["--lookup", "0", "--window", "1"]
        cfg["log"] = str(logd / f"{tag}-engine.log")
        cp = OUT / f"arm{arm}-{tag}.json"
        cp.write_text(json.dumps(cfg, indent=2))
        cmd = ["python", "serve/server.py", "--engine", "strata", "--config", str(cp), "--host", "127.0.0.1",
               "--port", str(PORT[arm])]
        cwd = HS_CWD
    out = open(logd / f"{tag}.out", "w")
    err = open(logd / f"{tag}.err", "w")
    t0 = time.time()
    proc = subprocess.Popen(cmd, cwd=cwd, env=env, stdout=out, stderr=err)
    OWNED.write_text(str(proc.pid) + "\n")
    return proc, t0


def mark_owned(proc):
    OWNED.write_text("\n".join(str(p) for p in descendants(proc.pid)) + "\n")


def wait_ready(arm, proc, limit=900):
    for _ in range(limit // 2):
        if proc.poll() is not None:
            return False
        try:
            http("GET", PORT[arm], "/v1/models", timeout=3)
            mark_owned(proc)
            return True
        except Exception:
            time.sleep(2)
    return False


def stop_server(proc):
    subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
    OWNED.write_text("")
    time.sleep(8)


def monitor_ok():
    try:
        age = time.time() - HEARTBEAT.stat().st_mtime
    except OSError:
        return False
    return age <= 5


def guard_stops():
    try:
        return sum(1 for ln in MONITOR_CSV.read_text().splitlines() if ln.endswith("GUARD_STOP"))
    except OSError:
        return 0


def monitor_window(t0, t1):
    ram, vfree = [], []
    try:
        for ln in MONITOR_CSV.read_text().splitlines()[-400:]:
            p = ln.split(",")
            if len(p) < 7 or p[0] == "ts":
                continue
            ts = datetime.fromisoformat(p[0]).timestamp()
            if t0 - 2 <= ts <= t1 + 2:
                ram.append(int(p[1]))
                vfree.append(int(p[3]))
    except Exception:
        pass
    return (min(ram) if ram else None, min(vfree) if vfree else None)


# ---------------------------------------------------------------- one attempt
def attempt(arm, prompt, answer):
    body = {"model": "qwen3.6-35b-a3b", "messages": [{"role": "user", "content": prompt}], "max_tokens": MAX_TOK,
            "temperature": 0, "seed": SEED, "stream": True, "cache_prompt": False, "stream_options": {"include_usage": True},
            "chat_template_kwargs": {"enable_thinking": False}}
    req = urllib.request.Request(f"http://127.0.0.1:{PORT[arm]}/v1/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    t0 = time.time()
    content, ttft, usage, timings, status, error = "", None, None, None, "completed", None
    reasoning = 0
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            for raw in r:
                if time.time() - t0 > CAP_S:
                    status = "timeout"
                    break
                line = raw.decode("utf-8", "replace").strip()
                if not line.startswith("data:") or line.endswith("[DONE]"):
                    continue
                ch = json.loads(line[5:])
                if ch.get("usage"):
                    usage = ch["usage"]
                if ch.get("timings"):
                    timings = ch["timings"]
                for c in ch.get("choices", []):
                    d = c.get("delta", {})
                    if d.get("reasoning_content"):
                        reasoning += 1
                    if (d.get("content") or d.get("reasoning_content")) and ttft is None:
                        ttft = time.time() - t0
                    content += d.get("content") or ""
    except socket.timeout:
        status, error = ("timeout", "socket") if time.time() - t0 >= CAP_S - 5 else ("error", "socket")
    except Exception as e:  # noqa: BLE001
        status, error = "error", f"{type(e).__name__}: {e}"
    t1 = time.time()
    elapsed = max(t1 - t0, 0.001)
    got = content.strip().strip(".`'\"")
    passed = status == "completed" and got == answer
    ram, vfree = monitor_window(t0, t1)
    return {"elapsed_seconds": round(elapsed, 3), "status": status, "passed": bool(passed), "error": error,
            "ttft_seconds": None if ttft is None else round(ttft, 3), "output_text": content[:200],
            "usage": usage, "timings": timings, "reasoning_deltas": reasoning,
            "min_avail_ram_mib": ram, "min_free_vram_mib": vfree, "t_start": t0}


def cmd_run(args):
    plan = json.loads(e62_offline.PLAN.read_text(encoding="utf-8"))
    sched = e62_offline.schedule(plan)
    sealed = json.loads((OUT / "probes.json").read_text(encoding="utf-8"))
    rows_path = OUT / "rows.jsonl"
    ledger_path = OUT / "ledger.jsonl"
    done = set()
    if rows_path.exists():
        done = {json.loads(ln)["key"] for ln in rows_path.read_text().splitlines() if ln.strip()}

    def ledger(**kw):
        kw["ts"] = datetime.now().isoformat()
        with ledger_path.open("a") as f:
            f.write(json.dumps(kw) + "\n")

    for cell in plan["development"]["cells"]:
        cid = cell["id"]
        probes = {p["probe"]: p for p in sealed["cells"][cid]["probes"]}
        for arm in CELL_ARM_ORDER[cid]:
            block = sorted([r for r in sched if r["cell"] == cid and r["arm"] == arm], key=lambda r: r["sequence"])
            todo = [r for r in block if r["key"] not in done]
            if not todo:
                continue
            if args.only and f"{cid}:{arm}" not in args.only:
                continue
            if not monitor_ok():
                ledger(event="abort", reason="monitor stale")
                sys.exit("monitor heartbeat stale")
            if avail_mib() < 4096:
                ledger(event="abort", reason=f"avail ram {avail_mib()} MiB < 4096 before load")
                sys.exit("not enough RAM to load")
            tag = f"{cid}-{arm}"
            proc, t0 = start_server(arm, cell["context_tokens"], tag)
            ready = wait_ready(arm, proc)
            ledger(event="load", cell=cid, arm=arm, ready=ready, load_seconds=round(time.time() - t0, 1),
                   avail_mib_after=avail_mib())
            if not ready:
                stop_server(proc)
                for r in todo:  # failure rows keep elapsed time = load wait, flagged as error
                    row = {**r, "elapsed_seconds": round(time.time() - t0, 1), "status": "error", "passed": False,
                           "error": "server_not_ready"}
                    with rows_path.open("a") as f:
                        f.write(json.dumps(row) + "\n")
                ledger(event="abort", reason="server not ready", cell=cid, arm=arm)
                sys.exit("server failed to load; collection stopped")
            try:
                # neutral unscored warmup
                attempt(arm, "Reply with the single word: ready.", "ready")
                gs0 = guard_stops()
                for r in todo:
                    if not monitor_ok():
                        ledger(event="abort", reason="monitor stale mid-block")
                        sys.exit("monitor stale")
                    pr = probes[r["probe"]]
                    res = attempt(arm, pr["prompt"], pr["answer"])
                    if guard_stops() > gs0 or proc.poll() is not None:
                        res["status"], res["passed"] = "resource_stop", False
                    row = {**r, **res, "prompt_sha256": pr["sha256"], "order_in_block": block.index(r) + 1}
                    with rows_path.open("a") as f:
                        f.write(json.dumps(row) + "\n")
                    print(r["key"], row["status"], row["passed"], row["elapsed_seconds"], flush=True)
                    if row["status"] in ("resource_stop", "interrupted") or proc.poll() is not None:
                        ledger(event="abort", reason="resource stop", key=r["key"])
                        sys.exit("resource stop; collection stopped")
                    if row["status"] in ("timeout", "error"):
                        ok = False
                        for _ in range(30):
                            try:
                                http("GET", PORT[arm], "/v1/models", timeout=3)
                                ok = True
                                break
                            except Exception:
                                time.sleep(2)
                        if not ok:
                            ledger(event="abort", reason="server unresponsive after failure", key=r["key"])
                            sys.exit("server unresponsive")
            finally:
                stop_server(proc)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("prep").set_defaults(fn=cmd_prep)
    r = sub.add_parser("run")
    r.add_argument("--only", nargs="*", help="restrict to cell:arm blocks, e.g. short:A")
    r.set_defaults(fn=cmd_run)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()

