"""Offline package integrity and saved-label checks; no inference or writes."""
import collections
import hashlib
import json
import runpy
from pathlib import Path

base = Path(__file__).resolve().parent
for item in json.loads((base / 'FILES.json').read_text())['files']:
    assert hashlib.sha256((base / item['path']).read_bytes()).hexdigest() == item['sha256'], item['path']

expected = {  # study: {arm: success count}, n rows
    'brief-t66h': ({'O': 23, 'P': 26}, 64), 'implementer-t66h': ({'S': 26, 'P': 26}, 64),
    'brief-fresh-1': ({'O': 16, 'P': 13}, 32), 'brief-fresh-2': ({'O': 15, 'P': 16}, 32)}
for study, (wins, n) in expected.items():
    rows = [json.loads(x) for x in (base / study / 'rows.jsonl').read_text().splitlines()]
    assert len(rows) == n, study
    got = collections.Counter(r['study_arm'] for r in rows if r['success'])
    assert dict(got) == wins, (study, dict(got))
    assert len({(r['study_arm'], r['task_id']) for r in rows}) == n, study
infra = [json.loads(x) for x in (base / 'brief-t66h/rows-infra-failed.jsonl').read_text().splitlines()]
assert len(infra) == 2 and all(r['failure_code'] == 'server_error' for r in infra)

runpy.run_path(str(base / 'scripts/analyze.py'), run_name='__main__')
print('PASS: all selected hashes; row accounting; success counts; all four analyses match saved values.')
