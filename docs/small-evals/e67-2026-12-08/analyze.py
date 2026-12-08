"""Offline arithmetic on selected saved scores; never makes inference requests."""
from collections import Counter, defaultdict
from pathlib import Path
import hashlib
import json

BASE = Path(__file__).resolve().parent

def analyze():
    output = {}
    for path in sorted((BASE / 'rows').glob('*.json')):
        rows = json.loads(path.read_text(encoding='utf-8'))
        groups = defaultdict(list)
        for row in rows:
            if row.get('development_only'):
                key = 'development'
            else:
                # Diagnostic support probes have 9 or 3 keys; matched cells have 12.
                key = '/'.join(str(row.get(k, '-')) for k in ['arm', 'kv', 'effort', 'length', 'total'])
            groups[key].append(row)
        result = {}
        for key, group in sorted(groups.items()):
            scored = [r for r in group if r.get('scored', True)]
            result[key] = {
                'stored_rows': len(group), 'scored_rows': len(scored),
                'correct': sum(r.get('correct', r.get('success', 0)) for r in scored),
                'total': sum(r.get('total', 1) for r in scored),
                'all_correct_rows': sum(r.get('correct', r.get('success', 0)) == r.get('total', 1) for r in scored),
                'finish_or_stop_counts': dict(Counter(r.get('code', r.get('finish', 'completed')) for r in group)),
                'collapse_calls': sum(r.get('collapses', 0) for r in scored),
                'calculator_calls': sum(r.get('calculator_calls', r.get('calc_calls', 0)) for r in scored),
            }
        output[path.stem] = result
    return output

def verify():
    manifest = json.loads((BASE / 'package-manifest.json').read_text(encoding='utf-8'))
    for entry in manifest['files']:
        path = BASE / entry['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256'], entry['path']
    return len(manifest['files'])

if __name__ == '__main__':
    summary = analyze()
    expected = json.loads((BASE / 'summary.json').read_text(encoding='utf-8'))
    assert summary == expected, 'Saved summary differs from reduced rows'
    assert sum(x['total'] for x in summary['calc-512k'].values()) == 0
    assert sum(x['total'] for x in summary['calc-compact-pilot'].values()) == 0
    assert sum(x['correct'] for x in summary['stage-c'].values()) == 34
    assert sum(x['correct'] for x in summary['fresh-gate'].values()) == 35
    print('Saved-score summary matches; stopped row and pilot excluded;', verify(), 'artifact hashes verified.')
