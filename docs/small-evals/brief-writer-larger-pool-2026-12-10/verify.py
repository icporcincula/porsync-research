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
assert len(rows) == 648
assert len({(r['rep'], r['study_arm'], r['task_id']) for r in rows}) == 648
wins = collections.Counter(r['study_arm'] for r in rows if r['success'])
assert dict(wins) == {'N': 78, 'P': 106, 'O': 100}, dict(wins)
assert collections.Counter(r['study_arm'] for r in rows) == {'N': 216, 'P': 216, 'O': 216}
assert len((base / 'brief-steps.jsonl').read_text().splitlines()) == 432
voided = [json.loads(x) for x in (base / 'brief-steps-voided.jsonl').read_text().splitlines()]
assert len(voided) == 1 and voided[0]['valid'] is False and voided[0]['brief_words'] == 0
sorting = [json.loads(x) for x in (base / 'failure-sorting.jsonl').read_text().splitlines()]
failed = {(r['rep'], r['study_arm'], r['task_id']) for r in rows if not r['success']}
assert len(sorting) == 364 and {(s['rep'], s['study_arm'], s['task_id']) for s in sorting} == failed
assert collections.Counter(s['category'] for s in sorting) == {'missing_file': 211, 'right_site_wrong_content': 142, 'missed_site': 11}

runpy.run_path(str(base / 'scripts/analyze.py'), run_name='__main__')
print('PASS: all selected hashes; row accounting; success counts; failure sorting; the analysis matches the saved values.')