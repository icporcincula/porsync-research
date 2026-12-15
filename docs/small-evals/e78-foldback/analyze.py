"""Reproduce E78 tables from the selected, text-free score file (NumPy)."""
import json
import sys
from pathlib import Path
from statistics import median

import numpy as np

ARMS = ['NC', 'ST', 'STL', 'DS', 'DL', 'DL+B', 'DL+K', 'B', 'DL+R']
KINDS = ['path', 'number', 'prohibition', 'decider', 'deadline', 'implied']


def ci(vector):
    # Resample streams. Each contributes its six correlated outcomes together.
    rng = np.random.default_rng(0)
    indices = rng.integers(0, 40, size=(10000, 40))
    draws = vector[indices].mean(axis=1)
    return [round(float(v), 6) for v in (vector.mean(), *np.quantile(draws, [.025, .975]))]


def analyze(rows):
    cells = {(r['seed'], r['kind'], r['arm']): r for r in rows}
    expected = {(s, k, a) for s in range(40) for k in KINDS for a in ARMS}
    if cells.keys() != expected or len(rows) != len(expected):
        raise ValueError('Missing, unexpected or duplicate cell')
    if any(type(r['ok']) is not bool for r in rows):
        raise ValueError('Non-boolean score')

    def matrix(a, field):
        return np.array([[cells[s, k, a][field] for k in KINDS] for s in range(40)], dtype=int)

    success = {a: matrix(a, 'ok') for a in ARMS}
    rates = {a: dict(correct=int(x.sum()), rate_ci=ci(x.mean(axis=1)),
                     by_kind=dict(zip(KINDS, x.sum(axis=0).tolist()))) for a, x in success.items()}
    pairs = {}
    for a, b in [('DS', 'ST'), ('DL', 'STL'), ('DL+B', 'DL'), ('DL+B', 'DL+K'),
                 ('DL+R', 'DL'), ('DL+B', 'B'), ('DL+B', 'NC'), ('DL+K', 'NC')]:
        diff = success[a] - success[b]
        pairs[f'{a} vs {b}'] = dict(delta_ci=ci(diff.mean(axis=1)), wins=int((diff > 0).sum()),
                                    losses=int((diff < 0).sum()))
    survival = {a: dict(zip(KINDS, matrix(a, 'survival').sum(axis=0).tolist())) for a in ARMS[1:5]}
    sentences = {a: dict(zip(KINDS, matrix(a, 'sentence').sum(axis=0).tolist()))
                 for a in ('DS', 'DL', 'ST', 'STL', 'B', 'DL+K')}
    sizes = {}
    for a, b in [('DS', 'ST'), ('DL', 'STL'), ('DL+K', 'DL+B')]:
        n, target = matrix(a, 'tokens'), matrix(b, 'tokens')
        if (n > target).any():
            raise ValueError('Budget violation')
        sizes[a] = dict(mean=float(n.mean()), target=float(target.mean()),
                        max_gap=int((target - n).max()))
    calls = matrix('DL+R', 'reads')
    if calls.min() < 0 or calls.max() > 3:
        raise ValueError('Tool limit violation')
    recall = dict(probes=int((calls > 0).sum()), calls=int(calls.sum()), cap=int((calls == 3).sum()),
                  malformed=int(matrix('DL+R', 'bad').sum()))
    times = {a: round(median(r['build_ms'] for r in rows if r['arm'] == a), 2) for a in ARMS[1:5]}
    brief = matrix('DL+B', 'tokens')
    return dict(scores=rates, paired=pairs, survival=survival, sentence_counts=sentences,
                sizes=sizes, recall=recall,
                median_build_ms=times, brief_fired=int((brief > 0).sum()),
                brief_mean=float(brief.mean()), worker_seconds=round(sum(r['total_s'] for r in rows), 2))


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('scores.jsonl')
    print(json.dumps(analyze([json.loads(s) for s in path.read_text().splitlines()]), indent=2))
