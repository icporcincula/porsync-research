from pathlib import Path
import json
data=json.loads(Path(__file__).with_name('eligibility.json').read_bytes())
rows=data['tasks']
assert [x['index'] for x in rows]==list(range(20))
for row in rows:
    rc=row['results']
    assert rc['baseHidden']==1 and rc['baseFull']==rc['baseVisible']==rc['refHidden']==rc['refCombined']==0
    assert row['eligible']==(row['env_match'] and rc['refVisible']==rc['refFull']==0)
ok=[x for x in rows if x['eligible']]
assert len(ok)==15 and data['minimum_each']==12 and data['repeats']==2
print('Eligible',len(ok),'planned',len(ok)*2,'minimum verified per repeat',data['minimum_each'])
