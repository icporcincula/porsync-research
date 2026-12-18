import json, pathlib, statistics
p=pathlib.Path(__file__).resolve().parent
rows=json.loads((p/'rows.json').read_text())
s={}
for arm in ['stock','generated','verified']:
 r=[x for x in rows if x['arm']==arm]
 s[arm]={'scheduled':len(r),'http_500':sum(x['http_status']==500 for x in r),'C':sum(x['candidate_pass'] for x in r),'R':sum(x['returned_pass'] for x in r),'T':sum(x['returned_repair'] for x in r),'usage_observed':sum(x['usage'] is not None for x in r)}
s['paired_slot_time']={}
for a,b in [('verified','generated'),('verified','stock'),('generated','stock')]:
 aa={x['task']:x for x in rows if x['arm']==a};bb={x['task']:x for x in rows if x['arm']==b}
 s['paired_slot_time'][a+' minus '+b]={'n':len(aa.keys()&bb.keys()),'median_seconds':statistics.median(aa[t]['slot_seconds']-bb[t]['slot_seconds'] for t in aa.keys()&bb.keys())}
print(json.dumps(s,indent=2))
