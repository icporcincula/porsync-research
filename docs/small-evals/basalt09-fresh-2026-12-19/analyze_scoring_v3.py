"""Offline scored ordinal accounting; no private files or model calls."""
import csv,json,math
from pathlib import Path
p=Path(__file__).parent
s=json.loads((p/'scoring-resume-v3.json').read_text())
r=list(csv.DictReader((p/'scored175.csv').open()))
h=list(csv.DictReader((p/'rows.csv').open()))
assert len(r)==len(h)==s['gemma_scored']==175
assert {int(x['ordinal']) for x in r}==set(range(1,176))
assert all(x['passed'] in ('0','1') and x['model']=='gemma26' and x['repeat']=='1' for x in r)
assert sum(int(x['passed']) for x in r)==s['gemma_passed']==136
assert math.isclose(s['gemma_pass_at_1'],136/175)
assert all({k:v for k,v in a.items() if k!='passed'}=={k:v for k,v in b.items() if k!='passed'} for a,b in zip(r,h))
for difficulty,expected in s['difficulty'].items():
 a=[x for x in r if x['difficulty']==difficulty]
 assert len(a)==expected['n'] and sum(int(x['passed']) for x in a)==expected['passed']
assert s['qwen_saved']>=2 and not s['quality_comparison_available']
assert s['review_gate']==350 and not s['repeat_approval_written']
assert s['cpu_tests']==6 and s['checkpoint175_unchanged'] and s['frozen_sources_unchanged']
assert s['old488_untouched'] and s['old_stop_unchanged'] and not s['new_stop_present']
assert sum(x['finish']=='length' for x in r)==4
print('Gemma repeat1 136/175 (77.71%); exact historical rows preserved; Qwen ongoing; gate350 pending.')
