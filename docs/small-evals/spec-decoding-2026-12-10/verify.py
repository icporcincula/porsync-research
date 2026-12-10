"""Offline package integrity and saved-label checks; no inference or writes."""
import collections
import hashlib
import json
import runpy
from pathlib import Path

base = Path(__file__).resolve().parent
for item in json.loads((base / 'FILES.json').read_text())['files']:
    assert hashlib.sha256((base / item['path']).read_bytes()).hexdigest() == item['sha256'], item['path']

rows = [json.loads(x) for x in (base / 'rows.jsonl').read_text().splitlines()]
assert len(rows) == 288
assert len({(r['rep'], r['e74_arm'], r['task_id']) for r in rows}) == 288
assert collections.Counter(r['e74_arm'] for r in rows) == {'S': 144, 'Z': 144}
wins = collections.Counter(r['e74_arm'] for r in rows if r['success'])
assert dict(wins) == {'S': 72, 'Z': 72}, dict(wins)
assert len({r['task_id'] for r in rows}) == 72
assert len(base.joinpath('phases.jsonl').read_text().splitlines()) == 72
runpy.run_path(str(base / 'scripts/analyze.py'), run_name='__main__')
print('PASS: all selected hashes; row accounting; success counts; the analysis matches the saved values.')
