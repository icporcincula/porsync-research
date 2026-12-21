"""Check paired results against the historical inference rows and frozen analysis."""
import json
from collections import Counter
from pathlib import Path
from analyze import analysis

root = Path(__file__).resolve().parent
data = json.loads((root / 'scored.json').read_text())
prior = json.loads((root / 'inference-blocked.json').read_text())
rows = data['rows']
assert data['population'] == prior['population']
pairs = {}
for r, old in zip(rows, prior['rows'], strict=True):
    assert type(r['verified']) is bool
    assert r == dict(old, judge_state='scored', verified=r['verified'])
    pairs.setdefault((r['problem'], r['repeat']), {})[r['arm']] = r
assert len(pairs) == 48 and all(set(p) == {'off', 'on'} for p in pairs.values())
assert data['analysis'] == analysis(rows, data['population'])
for repeat in (1, 2, None):
    part = [p for (_, n), p in pairs.items() if repeat is None or n == repeat]
    print(repeat or 'total', 'passes', {a: sum(p[a]['verified'] for p in part) for a in ('off', 'on')})
    print('Passing arms', Counter(tuple(a for a in ('off', 'on') if p[a]['verified']) for p in part))
print('Shorter requests with drafting', sum(p['on']['request_seconds'] < p['off']['request_seconds'] for p in pairs.values()))
for name, result in data['analysis'].items():
    limits = result['intervals']
    print(name, 'gate met', limits['verified_hour_ratio']['interval'][0] > 1 and
          limits['pass_difference']['interval'][0] >= -0.10)
