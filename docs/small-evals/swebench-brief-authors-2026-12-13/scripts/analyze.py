"""Recompute pass counts, mean turns and exact sign tests from rows.jsonl; compare with analysis.json if present (--write to create)."""
import json, sys
from math import comb
from pathlib import Path

root = Path(__file__).resolve().parent.parent
rows = [json.loads(l) for l in (root / 'rows.jsonl').read_text(encoding='utf-8').splitlines()]
R = {}
for r in rows:
    R.setdefault(r['arm'], {})[r['instance_id']] = r
ids = sorted(R['none'])


def sign(a, b):
    x = sum(1 for i in ids if R[a][i]['passed'] and not R[b][i]['passed'])
    y = sum(1 for i in ids if R[b][i]['passed'] and not R[a][i]['passed'])
    n, k = x + y, min(x, y)
    p = min(1.0, 2 * sum(comb(n, j) for j in range(k + 1)) / 2 ** n) if n else 1.0
    return {'a_only': x, 'b_only': y, 'p': round(p, 4)}


res = {'n_tasks': len(ids), 'arms': {}, 'sign': {}}
for a in R:
    res['arms'][a] = {'passed': sum(R[a][i]['passed'] for i in ids),
                      'mean_turns': round(sum(R[a][i]['turns'] for i in ids) / len(ids), 1)}
for a in ['self', 'astra', 'sol', 'opus', 'vague']:
    res['sign'][a + '_vs_none'] = sign(a, 'none')
for a, b in [('opus', 'self'), ('opus', 'astra'), ('opus', 'sol'), ('vague', 'opus'), ('vague', 'self'), ('vague', 'astra'), ('vague', 'sol')]:
    res['sign'][a + '_vs_' + b] = sign(a, b)
fl = ['django__django-' + n for n in '12965 14011 14034 15280 16560 16662'.split()]
nf = [i for i in ids if i not in fl]
res['unflagged_21_passed'] = {a: sum(R[a][i]['passed'] for i in nf) for a in R}
f = root / 'analysis.json'
if '--write' in sys.argv:
    f.write_text(json.dumps(res, indent=1, sort_keys=True))
else:
    assert json.loads(f.read_text()) == json.loads(json.dumps(res, sort_keys=True)), 'analysis.json mismatch'
print(json.dumps(res, indent=1, sort_keys=True))
