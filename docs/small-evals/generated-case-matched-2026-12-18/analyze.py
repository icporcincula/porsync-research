"""Offline analysis of rows.json (standard library only): python -B analyze.py"""
import collections, json, math, pathlib

rows = json.loads(pathlib.Path(__file__).with_name('rows.json').read_text(encoding='utf-8'))
assert len(rows) == 24
tasks = sorted({r['task'] for r in rows})
assert len(tasks) == 12


def mcnemar(b, c):
    n = b + c
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, k) for k in range(0, min(b, c) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


pairs = {}
for t in tasks:
    pair = {r['arm']: r for r in rows if r['task'] == t}
    assert set(pair) == {'stock', 'generated'} and pair['stock']['inputs'] == pair['generated']['inputs']
    pairs[t] = pair
    g = pair['generated']
    print(t, *[(a, pair[a]['candidate_pass'], pair[a]['returned_success'], pair[a]['status'], pair[a]['reason'],
                pair[a]['corrections']) for a in ('stock', 'generated')],
          'regen', g['case_regenerations'], g.get('case_labels'))

for metric in ('candidate_pass', 'returned_success'):
    cells = collections.Counter((p['stock'][metric], p['generated'][metric]) for p in pairs.values())
    both, stock_only, gen_only, neither = (cells[(True, True)], cells[(True, False)], cells[(False, True)],
                                           cells[(False, False)])
    print(metric, dict(both=both, stock_only=stock_only, generated_only=gen_only, neither=neither,
                       exact_mcnemar_p=round(mcnemar(stock_only, gen_only), 4)))

keys = ['wall_seconds', 'request_seconds', 'requests', 'retries', 'prompt_tokens', 'completion_tokens',
        'cached_tokens', 'missing_usage', 'request_errors', 'turns', 'case_requests',
        'case_prompt_tokens', 'case_completion_tokens']
for arm in ('stock', 'generated'):
    rr = [r for r in rows if r['arm'] == arm]
    print(arm, dict(candidate_pass=sum(r['candidate_pass'] for r in rr),
                    returned_success=sum(r['returned_success'] for r in rr),
                    false_completion=sum(r['false_completion'] for r in rr),
                    statuses=dict(collections.Counter(f"{r['status']}/{r['reason']}" for r in rr)),
                    corrections=sum(r['corrections'] for r in rr),
                    case_regenerations=sum(r['case_regenerations'] for r in rr),
                    hidden_assertions=f"{sum(r['hidden_pass'] for r in rr)}/{sum(r['hidden_total'] for r in rr)}",
                    **{k: round(sum(r[k] for r in rr), 3) for k in keys}))

gen = [r for r in rows if r['arm'] == 'generated']
labels = collections.Counter(l.split(':')[0] + ':' + l.split(':')[1] for r in gen for l in r.get('case_labels', []))
print('generated case labels (all tries)', dict(labels))
print('final case valid', collections.Counter(str(r.get('final_case_valid')) for r in gen))
blocked = [r for r in gen if r['status'] != 'done']
print('generated not-done', [(r['task'], r['status'], r['reason'], r['candidate_pass'], r.get('final_case_valid'),
                               r.get('candidate_matches_final_case')) for r in blocked])
