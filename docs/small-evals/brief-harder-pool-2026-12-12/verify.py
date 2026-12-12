"""Offline package integrity and saved-label checks; no inference or writes."""
import collections
import hashlib
import json
import runpy
from pathlib import Path

base = Path(__file__).resolve().parent
for item in json.loads((base / 'FILES.json').read_text())['files']:
    assert hashlib.sha256((base / item['path']).read_bytes()).hexdigest() == item['sha256'], item['path']

EXPECT = {'t74x': {'N': 113, 'P': 129}, 't75x': {'N': 60, 'P': 86}}
for pool, want in EXPECT.items():
    rows = [json.loads(x) for x in (base / f'rows-{pool}.jsonl').read_text().splitlines()]
    assert len(rows) == 360
    assert len({(r['rep'], r['arm'], r['task_id']) for r in rows}) == 360
    assert collections.Counter(r['arm'] for r in rows) == {'N': 180, 'P': 180}
    assert len({r['task_id'] for r in rows}) == 60
    wins = collections.Counter(r['arm'] for r in rows if r['success'])
    assert dict(wins) == want, (pool, dict(wins))
runpy.run_path(str(base / 'scripts/analyze.py'), run_name='__main__')
print('PASS: all selected hashes; row accounting; success counts; the analysis matches the saved values.')
