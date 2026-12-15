"""Reproduce E79 tables from the text-free score file (NumPy only).

    python analyze.py scores.jsonl [hits.jsonl]
"""
import json
import sys

import numpy as np

ARMS = ['NC', 'STL', 'DL', 'K', 'BM25', 'EMB', 'RND', 'DL+K', 'DL+RND', 'DL+B', 'STL+K', 'STL+EMB']
EXPLICIT = ['path', 'number', 'prohibition', 'decider', 'deadline']
LEVELS = ['L0', 'L1', 'L2', 'L3']
GROUPS = {'L0': ['L0'], 'L1': ['L1'], 'L2': ['L2'], 'L3': ['L3'], 'L2+L3': ['L2', 'L3']}


def ci(vector):
    rng = np.random.default_rng(0)
    draws = vector[rng.integers(0, 40, size=(10000, 40))].mean(axis=1)
    return [round(float(v), 4) for v in (vector.mean(), *np.quantile(draws, [.025, .975]))]


def analyze(rows):
    cells = {(r['seed'], r['arm'], r['kind'], r['level']): bool(r['ok']) for r in rows}
    keys = {(s, a, k, lv) for s in range(40) for a in ARMS for k in EXPLICIT for lv in LEVELS}
    keys |= {(s, a, 'implied', 'I') for s in range(40) for a in ARMS}
    if cells.keys() != keys or len(rows) != len(keys):
        raise ValueError('missing, unexpected or duplicate cell')

    def per_log(arm, group):
        return np.array([np.mean([cells[s, arm, k, lv] for k in EXPLICIT for lv in GROUPS[group]])
                         for s in range(40)])

    out = {'rates': {}, 'implied': {}, 'contrasts': {}}
    for a in ARMS:
        out['rates'][a] = {g: dict(correct=int(round(per_log(a, g).sum() * 5 * len(GROUPS[g]))),
                                   of=200 * len(GROUPS[g]), rate_ci=ci(per_log(a, g))) for g in GROUPS}
        out['implied'][a] = sum(cells[s, a, 'implied', 'I'] for s in range(40))

    def diff(a, b, g):
        return per_log(a, g) - per_log(b, g)

    c = out['contrasts']
    c['Q1 DL+K - K, L0'] = ci(diff('DL+K', 'K', 'L0'))
    c['Q2 DL+K - DL+RND, L0'] = ci(diff('DL+K', 'DL+RND', 'L0'))
    c['Q3 K L2+L3 - K L0'] = ci(per_log('K', 'L2+L3') - per_log('K', 'L0'))
    c['Q4 K drop - STL drop'] = ci((per_log('K', 'L0') - per_log('K', 'L2+L3'))
                                   - (per_log('STL', 'L0') - per_log('STL', 'L2+L3')))
    c['Q5 EMB - K, L2+L3'] = ci(diff('EMB', 'K', 'L2+L3'))
    for g in ('L0', 'L2+L3'):
        c[f'Q6 STL+EMB - STL, {g}'] = ci(diff('STL+EMB', 'STL', g))
        c[f'Q6 STL+K - STL, {g}'] = ci(diff('STL+K', 'STL', g))
    for a, b, g in [('K', 'NC', 'L0'), ('DL+K', 'NC', 'L0'), ('K', 'DL', 'L0'), ('STL+EMB', 'NC', 'L2+L3'),
                    ('EMB', 'STL', 'L2+L3'), ('DL+B', 'DL', 'L2+L3'), ('DL+K', 'DL+RND', 'L2+L3'),
                    ('BM25', 'K', 'L0')]:
        if a != b:
            c[f'{a} - {b}, {g}'] = ci(diff(a, b, g))
    return out


def hits(rows):
    table = {}
    for r in rows:
        if r['level'] == 'I':
            continue
        t = table.setdefault(r['retriever'], {lv: 0 for lv in LEVELS})
        t[r['level']] += bool(r['hit'])
    return table


if __name__ == '__main__':
    load = lambda p: [json.loads(x) for x in open(p, encoding='utf8') if x.strip()]  # noqa: E731
    result = analyze(load(sys.argv[1]))
    if len(sys.argv) > 2:
        result['hits_of_200'] = hits(load(sys.argv[2]))
    print(json.dumps(result, indent=1))
