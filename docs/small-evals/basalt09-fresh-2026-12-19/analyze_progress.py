"""Offline reduced partial accounting; no benchmark content or model calls."""
import csv,json,statistics
from pathlib import Path
p=Path(__file__).parent
x=json.loads((p/'stop-review-20261220.json').read_text(encoding='utf8'))
s=json.loads((p/'summary.json').read_text(encoding='utf8'))
r=list(csv.DictReader((p/'rows.csv').open()))
assert len(r)==x['attempts']==s['attempts']==175
assert len({(a['model'],a['repeat'],a['ordinal']) for a in r})==175
assert {int(a['ordinal']) for a in r}==set(range(1,176))
assert all(a['passed']=='' and a['model']=='gemma26' and a['repeat']=='1' for a in r)
assert all(int(a['draft_tokens'])==0 and int(a['code_present'])==1 for a in r)
assert all(int(a['reasoning_tokens'])+int(a['answer_tokens'])==int(a['completion_tokens']) for a in r)
assert sum(a['finish']=='length' for a in r)==s['blocks']['gemma26_r1']['length']==4
assert sum(int(a['length_with_final']) for a in r)==x['length_with_final']==4
assert sum(int(a['length_with_empty_final']) for a in r)==x['length_empty_final']==0
assert abs(sum(float(a['seconds']) for a in r)/3600-s['blocks']['gemma26_r1']['wall_hours'])<1e-9
assert statistics.median(float(a['server_decode_tokens_s']) for a in r)==x['median_server_decode_tokens_s']
assert x['scored']==0 and not x['quality_comparison_available'] and not x['approval_for_repeats_written']
print('175 saved, zero scored; code 175; length 4; drafts zero. No accuracy or paired comparison yet.')

assert x['state']=='paused_new_stop' and x['new_stop_present']
assert x['queue_server_engine_absent_at_review'] and x['port_unbound_at_review']
assert x['ambiguous_inflight']==0 and not x['followup_enabled']
assert [a['ordinal'] for a in x['syntax_parse_failures']]==[87,96,106,107]
assert [int(a['ordinal']) for a in sorted(r,key=lambda a:int(a['ordinal'])) if a['finish']=='length']==x['length_ordinals']==[96,106,107,110]
assert x['max_reasoning_tokens']==max(int(a['reasoning_tokens']) for a in r)==24577
assert abs(statistics.mean(float(a['seconds']) for a in r)-x['mean_request_seconds'])<0.001
prior=json.loads((p/'progress-20261220.json').read_text(encoding='utf8'))
assert prior['attempts']==162 and prior['state']=='inference_in_progress'
print('New STOP preserved; historical 162 observation retained; no scores, repeat approval or restart.')
