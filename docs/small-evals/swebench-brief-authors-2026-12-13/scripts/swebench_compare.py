import json
from math import comb
arms={'none':'batch-2026-12-13','self':'batch-P-2026-12-13','astra':'batch-astra-2026-12-13','sol':'batch-sol-2026-12-13','opus':'batch-opus-2026-12-13','vague':'batch-opusvague-2026-12-13'}
R={}
for k,v in arms.items():
    d={}
    for l in open(f'C:/swb/{v}/rows.jsonl'):
        r=json.loads(l); d[r['instance_id']]=r
    R[k]=d
valid=json.load(open('C:/swb/batch-opus-2026-12-13/selected.json'))
valid=[v if isinstance(v,str) else v.get('instance_id') for v in valid]
def sign(a,b):
    x=sum(1 for i in valid if R[a].get(i,{}).get('passed') and not R[b].get(i,{}).get('passed'))
    y=sum(1 for i in valid if R[b].get(i,{}).get('passed') and not R[a].get(i,{}).get('passed'))
    n=x+y; k=min(x,y)
    p=min(1,2*sum(comb(n,j) for j in range(k+1))/2**n) if n else 1
    return x,y,p
for k in R:
    ps=[R[k].get(i,{}).get('passed') for i in valid]
    t=[R[k][i]['turns'] for i in valid if i in R[k]]
    print(k,len(valid),sum(1 for p in ps if p),'avg turns %.1f'%(sum(t)/len(t)))
for a in ['self','astra','sol','opus','vague']:
    print(a,'vs none (a-only,none-only,p):',sign(a,'none'))
print('opus vs self',sign('opus','self'),'opus vs astra',sign('opus','astra'),'opus vs sol',sign('opus','sol'))
print('vague vs opus',sign('vague','opus'),'vague vs self',sign('vague','self'),'vague vs astra',sign('vague','astra'),'vague vs sol',sign('vague','sol'))
