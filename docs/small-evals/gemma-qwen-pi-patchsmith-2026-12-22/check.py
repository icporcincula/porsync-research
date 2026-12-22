"""Offline check of counts, the frozen rule and released script hashes."""
import json,hashlib
from pathlib import Path
D=Path(__file__).parent
res=json.loads((D/'results.json').read_bytes());pro=json.loads((D/'protocol.json').read_bytes())
a=res['attempts'];assert len(a)==60
assert sorted((x['model'],x['repeat'],x['index']) for x in a)==sorted((m,j,i) for m,j in pro['blocks'] for i in pro['task_indices'])
for x in a:
    ok=x['visible']==x['hidden']==x['full']==0
    assert ok==x['passed']==(x['category']=='verified')
n={(m,j):sum(x['passed'] for x in a if (x['model'],x['repeat'])==(m,j)) for m in ('gemma','qwen') for j in (1,2)}
tot={m:n[m,1]+n[m,2] for m in ('gemma','qwen')}
per={m:sum(x['seconds'] for x in a if x['model']==m)/tot[m] for m in tot}
lead='gemma' if tot['gemma']>tot['qwen'] else 'qwen';other='qwen' if lead=='gemma' else 'gemma'
clear=abs(tot['gemma']-tot['qwen'])>=4 and all(n[lead,j]>=n[other,j] for j in (1,2))
default=lead if clear else min(per,key=per.get)
assert clear==res['outcome']['clear_winner'] and default==res['outcome']['default_by_rule']
for name,h in pro['scripts'].items():
    assert hashlib.sha256((D/'scripts'/name).read_bytes()).hexdigest()==h['released_sha256'],name
for m in tot:
    print(m,n[m,1],n[m,2],'total',tot[m],'seconds per verified',round(per[m],1))
print('clear winner:',clear,'| default by frozen rule:',default)
