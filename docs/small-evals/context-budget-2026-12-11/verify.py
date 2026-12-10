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
assert len(rows) == 576
assert len({(r['rep'], r['e76_arm'], r['task_id']) for r in rows}) == 576
assert collections.Counter(r['e76_arm'] for r in rows) == {'B8': 144, 'B16': 144, 'B30': 144, 'B60': 144}
wins = collections.Counter(r['e76_arm'] for r in rows if r['success'])
assert dict(wins) == {'B8': 73, 'B16': 72, 'B30': 70, 'B60': 72}, dict(wins)
assert len({r['task_id'] for r in rows}) == 72
assert len(base.joinpath('phases.jsonl').read_text().splitlines()) == 144
runpy.run_path(str(base / 'scripts/analyze.py'), run_name='__main__')
print('PASS: all selected hashes; row accounting; success counts; the analysis matches the saved values.')
