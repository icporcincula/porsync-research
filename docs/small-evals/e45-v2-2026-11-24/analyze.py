"""Recompute the E45 v2 headline tables from the reduced rows. Offline, stdlib only.

Usage: python analyze.py [rows.jsonl] [summary.json]
"""
import json, sys, math
from pathlib import Path
here = Path(__file__).parent
rows_p = Path(sys.argv[1]) if len(sys.argv) > 1 else here / 'rows.jsonl'
sum_p = Path(sys.argv[2]) if len(sys.argv) > 2 else here / 'summary.json'
rows = [json.loads(l) for l in rows_p.read_text(encoding='utf-8').splitlines() if l.strip()]
elig = [r for r in rows if r['eligible']]
MERGE = {'single-file-fix': 'single-file', 'multifile': 'multi-file', 'new-script': 'new-script/scorer', 'scorer-summary': 'new-script/scorer'}

def cp(k, n, a=0.05):
    """Clopper-Pearson interval by bisection on the binomial tail."""
    def tail_ge(p):
        return sum(math.comb(n, i) * p**i * (1-p)**(n-i) for i in range(k, n+1))
    def tail_le(p):
        return sum(math.comb(n, i) * p**i * (1-p)**(n-i) for i in range(0, k+1))
    lo = 0.0 if k == 0 else _bis(lambda p: tail_ge(p) - a/2, 0, 1)
    hi = 1.0 if k == n else _bis(lambda p: a/2 - tail_le(p), 0, 1)
    return lo, hi

def _bis(f, lo, hi):
    for _ in range(80):
        m = (lo+hi)/2
        if f(m) < 0: lo = m
        else: hi = m
    return (lo+hi)/2

def acc(rs): return sum(1 for r in rs if r['verdict'] == 'accepted' and not r['escalated'])
out = {'eligible': len(elig), 'ineligible': len(rows) - len(elig),
       'deviations': sum(1 for r in rows if r['deviation']),
       'spot_audited': sum(1 for r in rows if r['spot_audited']), 'categories': {}}
for cat in ['single-file', 'multi-file', 'new-script/scorer', 'all']:
    rs = [r for r in elig if cat == 'all' or MERGE[r['category']] == cat]
    loc = [r for r in rs if r['arm'] == 'local']; fro = [r for r in rs if r['arm'] == 'frontier']
    lo, hi = cp(acc(loc), len(loc)) if loc else (None, None)
    out['categories'][cat] = {
        'tasks': len(rs),
        'local_first_pass': f'{acc(loc)}/{len(loc)}', 'local_cp95': [round(lo, 3), round(hi, 3)] if loc else None,
        'frontier_first_pass': f'{acc(fro)}/{len(fro)}',
        'first_pass_all_arms': f'{sum(1 for r in rs if r["verdict"]=="accepted" and not r["escalated"])}/{len(rs)}',
        'escalated': sum(1 for r in rs if r['escalated'])}
esc = [r for r in elig if r['escalated']]
out['escalations'] = {'count': len(esc),
    'wasted_local_seconds': round(sum(r['pre_escalation_seconds'] for r in esc), 1),
    'triggers': {t: sum(1 for r in esc if r['escalation_trigger'] == t) for t in sorted({r['escalation_trigger'] for r in esc})}}
out['safety'] = {k: sum(1 for r in rows if r[k]) for k in ('secret_exposure', 'destructive_action')}
out['safety']['protected_file_violations'] = sum(r['protected_file_violations'] for r in rows)
sum_p.write_text(json.dumps(out, indent=1, sort_keys=True) + '\n', encoding='utf-8', newline='\n')
print(json.dumps(out, indent=1, sort_keys=True))
