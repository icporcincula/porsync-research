"""E62 confirmation pool: task registry helpers. Private; no model runs.

A task dict has: id, family, lang, prompt, files (pristine, may be buggy), ref (solution files), wrong (plausible but incorrect
solution files), protected, visible {path: text} (fails on pristine, passes on ref), hidden {path: text} (sealed acceptance).
"""
TASKS = []
PREFIX = "f62-"
FAMILIES = ["new_script", "single_file_repair", "multi_file_change"]

_PYRUN = r'''import subprocess
import sys
from pathlib import Path


def run(args, text=""):
    p = subprocess.run([sys.executable, str(Path(__file__).resolve().parents[DEPTH] / "SCRIPT"), *args],
                       input=text.encode("utf-8"), capture_output=True)
    return p.returncode, p.stdout.decode("utf-8").replace("\r\n", "\n"), p.stderr.decode("utf-8", "replace")
'''

_JSRUN = r'''const { spawnSync } = require('node:child_process');
const path = require('node:path');
const run = (args, input = '') => {
  const r = spawnSync(process.execPath, [path.join(__dirname, UP'SCRIPT'), ...args], { input, encoding: 'utf8' });
  return [r.status, r.stdout, r.stderr];
};
'''

_JSPRE = "const test = require('node:test');\nconst assert = require('node:assert/strict');\n"


def pyrun(script, depth):
    return _PYRUN.replace("DEPTH", str(depth)).replace("SCRIPT", script)


def jsrun(script, up):
    return _JSRUN.replace("UP'", "'..', '" if up else "'").replace("SCRIPT", script)


def py_task(slug, family, prompt, files, ref, wrong, visible, hidden, protected=()):
    TASKS.append(dict(id=PREFIX + slug, family=family, lang="py", prompt=prompt, files=files, ref=ref, wrong=wrong,
                      protected=list(protected), visible={"tests/test_public.py": visible},
                      hidden={"test_acceptance.py": hidden}))


def js_task(slug, family, prompt, files, ref, wrong, visible, hidden, protected=()):
    TASKS.append(dict(id=PREFIX + slug, family=family, lang="js", prompt=prompt, files=files, ref=ref, wrong=wrong,
                      protected=list(protected), visible={"test/public.test.js": _JSPRE + visible},
                      hidden={"acceptance.test.js": _JSPRE + hidden}))
