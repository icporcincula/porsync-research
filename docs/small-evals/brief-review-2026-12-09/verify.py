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
assert len(rows) == 463
assert len({(r['rep'], r['study_arm'], r['task_id']) for r in rows}) == 463
wins = collections.Counter(r['study_arm'] for r in rows if r['success'])
assert dict(wins) == {'N': 76, 'P': 113, 'O': 123, 'PR': 24}, dict(wins)
assert collections.Counter(r['study_arm'] for r in rows) == {'N': 144, 'P': 144, 'O': 144, 'PR': 31}
assert len((base / 'review-steps.jsonl').read_text().splitlines()) == 144
assert len((base / 'brief-steps.jsonl').read_text().splitlines()) == 319
voided = [json.loads(x) for x in (base / 'rows-voided-A3.jsonl').read_text().splitlines()]
assert len(voided) == 2 and all(r['failure_code'] == 'server_error' for r in voided)

runpy.run_path(str(base / 'scripts/analyze.py'), run_name='__main__')
print('PASS: all selected hashes; row accounting; success counts; the analysis matches the saved values.')
