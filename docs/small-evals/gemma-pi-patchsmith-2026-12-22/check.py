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

attempts=json.loads(Path(__file__).with_name('attempts.json').read_bytes())
assert [(x['index'],x['repeat']) for x in attempts]==[(x['index'],1) for x in ok[:2]]
a,b=attempts
assert not a['brief'] and b['brief'] and b['proposal']
assert b['scope'] and b['extra_files']==1 and b['allowed_files_changed']==0
assert b['auto_finish'] and b['visible_exit']==0 and b['regression_exit']==1
assert not any(x['passed'] for x in attempts)
print('Stopped on scope violation. Two attempted, 28 unrun. No accuracy estimate.')

v2=json.loads(Path(__file__).with_name('v2-protocol.json').read_bytes())
assert v2['eligible_indices']==[x['index'] for x in ok]
assert v2['planned_attempts']==30 and v2['repeats']==2 and v2['minimum_verified_each_repeat']==12 and v2['allowed_scope_violations']==0
print('Corrected run protocol matches the original eligible set.')

res=json.loads(Path(__file__).with_name('v2-resume.json').read_bytes())
assert res['rule_changed'] is False and res['scored_retries']==0 and len(res['finished_rows'])==8
assert res['freeze_sha256']==v2['freeze_sha256'] and not res['cut_off']['outcome_observed']
print('Resume record keeps 8 finished rows and the frozen rule.')

out=json.loads(Path(__file__).with_name('v2-results.json').read_bytes())
att=out['attempts'];assert len(att)==30 and out['freeze_sha256']==v2['freeze_sha256']
got={}
for x in att:
    ok=x['visible']==x['hidden']==x['full']==0
    assert ok==x['passed']==(x['category']=='verified') and not x['scope']
    got[x['repeat'],x['index']]=x
assert sorted(got)==[(j,i) for j in (1,2) for i in sorted(v2['eligible_indices'])]
for j in (1,2):
    n=sum(x['passed'] for x in att if x['repeat']==j)
    assert n==out['summary'][str(j)]['verified']
    print('Repeat',j,'verified',n,'of 15; minimum',out['minimum_verified_each_repeat'])
for h in res['finished_rows']:
    assert got[h['repeat'],h['index']]['row_sha256']==h['row_sha256']
assert out['rule_met'] is False
