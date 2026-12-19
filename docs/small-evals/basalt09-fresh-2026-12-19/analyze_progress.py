"""Offline reduced partial accounting; no benchmark content or model calls."""
import csv,json,statistics
from pathlib import Path
p=Path(__file__).parent
x=json.loads((p/'progress-20261220.json').read_text(encoding='utf8'))
s=json.loads((p/'summary.json').read_text(encoding='utf8'))
r=list(csv.DictReader((p/'rows.csv').open()))
assert len(r)==x['attempts']==s['attempts']==162
assert len({(a['model'],a['repeat'],a['ordinal']) for a in r})==162
assert {int(a['ordinal']) for a in r}==set(range(1,163))
assert all(a['passed']=='' and a['model']=='gemma26' and a['repeat']=='1' for a in r)
assert all(int(a['draft_tokens'])==0 and int(a['code_present'])==1 for a in r)
assert all(int(a['reasoning_tokens'])+int(a['answer_tokens'])==int(a['completion_tokens']) for a in r)
assert sum(a['finish']=='length' for a in r)==s['blocks']['gemma26_r1']['length']==4
assert sum(int(a['length_with_final']) for a in r)==x['length_with_final']==4
assert sum(int(a['length_with_empty_final']) for a in r)==x['length_empty_final']==0
assert abs(sum(float(a['seconds']) for a in r)/3600-s['blocks']['gemma26_r1']['wall_hours'])<1e-9
assert statistics.median(float(a['server_decode_tokens_s']) for a in r)==x['median_server_decode_tokens_s']
assert x['scored']==0 and not x['quality_comparison_available'] and not x['approval_for_repeats_written']
print('162 saved, zero scored; code 162; length 4; drafts zero. No accuracy or paired comparison yet.')
