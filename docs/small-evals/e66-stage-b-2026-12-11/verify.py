"""Offline package integrity, saved-label and analysis checks; no inference or writes."""
import collections
import hashlib
import importlib.util
import json
from pathlib import Path

base = Path(__file__).resolve().parent
for item in json.loads((base / 'FILES.json').read_text())['files']:
    assert hashlib.sha256((base / item['path']).read_bytes()).hexdigest() == item['sha256'], item['path']

rows = [json.loads(x) for x in (base / 'rows.jsonl').read_text().splitlines()]
assert len(rows) == 256
assert len({(r['model'], r['harness'], r['task'], r['repeat']) for r in rows}) == 256
assert collections.Counter((r['model'], r['harness']) for r in rows) == {
    ('inkling', 'freehand'): 64, ('inkling', 'patchsmith'): 64, ('bonsai', 'freehand'): 64, ('bonsai', 'patchsmith'): 64}
wins = collections.Counter((r['model'], r['harness']) for r in rows if r['success'])
assert dict(wins) == {('inkling', 'freehand'): 45, ('inkling', 'patchsmith'): 35,
                      ('bonsai', 'freehand'): 46, ('bonsai', 'patchsmith'): 13}, dict(wins)
assert len({r['task'] for r in rows}) == 32 and all(r['valid'] for r in rows)

spec = importlib.util.spec_from_file_location('e66_analyze', base / 'scripts' / 'e66_analyze.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
got = json.loads(json.dumps(mod.analyze(rows)))
saved = json.loads((base / 'analysis.json').read_text())
assert got == saved, 'analysis differs from the saved values'
print('PASS: selected hashes; row accounting; success counts; the frozen analyzer reproduces the saved analysis.')
