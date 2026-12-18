import json,collections,pathlib
rows=json.loads(pathlib.Path(__file__).with_name('rows.json').read_text())
assert len(rows)==20
for task in sorted({r['task'] for r in rows}):
 pair=[r for r in rows if r['task']==task];assert len(pair)==2 and pair[0]['inputs']==pair[1]['inputs']
 print(task,[(r['arm'],r['candidate_pass'],r['returned_success'],r['status'],r['reason'],r['corrections']) for r in pair])
for arm in ['stock','generated']:
 rr=[r for r in rows if r['arm']==arm];done=sum(r['status']=='done' for r in rr)
 print(arm,dict(candidate_pass=sum(r['candidate_pass'] for r in rr),returned_success=sum(r['returned_success'] for r in rr),false_completion=sum(r['false_completion'] for r in rr),done=done,statuses=dict(collections.Counter(r['status'] for r in rr)),corrections=sum(r['corrections'] for r in rr),**{k:sum(r[k] for r in rr) for k in ['wall_seconds','request_seconds','requests','retries','prompt_tokens','completion_tokens','cached_tokens','missing_usage']}))
