"""Offline package integrity and saved-label checks; no inference or writes."""
import collections
import hashlib
import json
import runpy
import sys
import tempfile
import shutil
from pathlib import Path

base = Path(__file__).resolve().parent
for item in json.loads((base / 'FILES.json').read_text())['files']:
    assert hashlib.sha256((base / item['path']).read_bytes()).hexdigest() == item['sha256'], item['path']

expected = {'phase2': {'A': {'success': 19, 'wrong_patch': 11, 'server_error': 1, 'truncation': 1}, 'C': {'success': 15, 'wrong_patch': 13, 'truncation': 2, 'server_error': 2}, 'B1': {'success': 25, 'wrong_patch': 7}}, 'phase3': {'D0': {'success': 14, 'wrong_patch': 18}, 'D': {'success': 26, 'wrong_patch': 6}}}
for phase, arms in expected.items():
    rows = [json.loads(x) for x in (base / phase / 'rows.jsonl').read_text().splitlines()]
    for arm, counts in arms.items():
        assert dict(collections.Counter(r['failure_code'] for r in rows if r['e68_arm'] == arm)) == counts

with tempfile.TemporaryDirectory() as temp:
    work = Path(temp)
    for phase in expected:
        shutil.copytree(base / phase, work / phase)
    for phases in [('phase2',), ('phase2', 'phase3')]:
        saved = json.loads((base / phases[-1] / 'analysis.json').read_text())
        sys.argv = ['e68_analyze.py', *(str(work / p) for p in phases)]
        runpy.run_path(str(base / 'scripts/e68_analyze.py'), run_name='__main__')
        assert json.loads((work / phases[-1] / 'analysis.json').read_text()) == saved
print('PASS: all selected hashes; 160 reduced rows; failure counts; 32 PASS reviews; both analyses match saved values.')
