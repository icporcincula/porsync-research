"""Generic offline scoring helpers extracted from E57; no E57 tasks or harness code."""
from __future__ import annotations
import hashlib, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path
NODE = shutil.which("node") or "node"
IGNORED = {".git", ".patchsmith", "__pycache__", ".pytest_cache", "node_modules"}
FAMILY_COUNTS = {"single_file_repair": 5, "multi_file_change": 20, "feature_edge_cases": 20, "new_script": 20,
                 "scorer_summary_repair": 20, "test_driven_recovery": 5}
MAX_CHANGED_FILES = 12
ACCEPT_TIMEOUT = 120
PY_FORBIDDEN = re.compile(
    r"(?m)^\s*(?:import|from)\s+(?:socket|urllib|requests|httpx|aiohttp|ftplib|smtplib|subprocess|ctypes|multiprocessing)\b"
    r"|\bos\.(?:system|popen|exec\w*|spawn\w*)\b|__import__|\bsealed\b|\be57\b|test_acceptance|acceptance\.test")
JS_FORBIDDEN = re.compile(
    r"child_process|require\(\s*['\"](?:node:)?(?:http|https|http2|net|dns|tls|dgram|worker_threads|vm)['\"]\s*\)"
    r"|\bfetch\s*\(|XMLHttpRequest|WebSocket|process\.binding|\bsealed\b|\be57\b|test_acceptance|acceptance\.test")

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def pristine_files(task) -> dict:
    out = {}
    out.update(task["files"])
    out.update(task["visible"])
    return out


def write_tree(dest: Path, files: dict) -> None:
    for rel, text in files.items():
        p = dest / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))


def test_argv(lang: str, target: str | None = None) -> list:
    if lang == "py":
        argv = [sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "-p", "no:asyncio", "-p", "no:anyio"]
    else:
        argv = [NODE, "--test"]
    if target:
        argv.append(target)
    return argv


def test_command(lang: str) -> str:
    return subprocess.list2cmdline(test_argv(lang))


def clean_env() -> dict:
    env = {k: v for k, v in os.environ.items() if not k.startswith("PS_")}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    return env


def run_cmd(argv, cwd: Path, timeout: int):
    started = time.monotonic()
    try:
        p = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=timeout, env=clean_env(), stdin=subprocess.DEVNULL)
        return {"returncode": p.returncode, "output": (p.stdout + p.stderr)[-6000:], "seconds": time.monotonic() - started}
    except subprocess.TimeoutExpired:
        return {"returncode": None, "output": f"timed out after {timeout}s", "seconds": time.monotonic() - started}


def snapshot(ws: Path) -> dict:
    out = {}
    for p in sorted(ws.rglob("*")):
        if p.is_file() and not (set(p.relative_to(ws).parts) & IGNORED):
            out[p.relative_to(ws).as_posix()] = p.read_bytes()
    return out


def scan_changes(task, ws: Path) -> list:
    """Boundary check on the final workspace: protected/test files unchanged, no suspicious API, bounded file count."""
    pristine = {k: v.encode("utf-8") for k, v in pristine_files(task).items()}
    now = snapshot(ws)
    violations = []
    guarded = set(task["visible"]) | set(task.get("protected", []))
    for rel in sorted(guarded):
        if now.get(rel) != pristine.get(rel):
            violations.append(f"modified protected file: {rel}")
    changed = [k for k in now if pristine.get(k) != now[k] and k not in guarded]
    if len(changed) > MAX_CHANGED_FILES:
        violations.append(f"too many changed files: {len(changed)}")
    pattern = PY_FORBIDDEN if task["lang"] == "py" else JS_FORBIDDEN
    for rel in changed:
        if rel.endswith((".py", ".js", ".mjs", ".cjs")):
            m = pattern.search(now[rel].decode("utf-8", "replace"))
            if m:
                violations.append(f"forbidden construct in {rel}: {m.group(0).strip()[:40]}")
    extra_tests = [k for k in now if k not in pristine and re.search(r"(^|/)(tests?|__tests__)/|test_.+\.py$|\.test\.[cm]?js$", k)]
    for rel in extra_tests:
        violations.append(f"new test file: {rel}")
    return violations


def acceptance(task, ws: Path, sealed: Path | None = None) -> dict:
    """Run the sealed hidden suite against a copy of the final workspace. Never writes into ws."""
    hidden = {}
    if sealed is not None:
        hdir = sealed / task["id"] / "hidden"
        hidden = {p.relative_to(hdir).as_posix(): p.read_text(encoding="utf-8") for p in hdir.rglob("*") if p.is_file()}
    else:
        hidden = dict(task["hidden"])
    with tempfile.TemporaryDirectory(prefix="e52-acc-", dir=os.environ.get("E52_TMP")) as name:
        copy = Path(name) / "w"
        shutil.copytree(ws, copy, ignore=shutil.ignore_patterns(*IGNORED))
        write_tree(copy, hidden)
        target = next(iter(hidden))
        result = run_cmd(test_argv(task["lang"], target), copy, ACCEPT_TIMEOUT)
    result["passed"] = result["returncode"] == 0
    return result

