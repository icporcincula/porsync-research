"""Recompute every count from raw rows, patches, transcripts and test logs. Writes results.json."""
import json,hashlib,re,collections,subprocess,statistics
from pathlib import Path
R=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
L=lambda p:json.loads(p.read_text('utf8'))
f=L(R/'freeze.json');assert sha(R/'freeze.json')=='c01fa81a575c72110a7f0bf9a8f24219536a69bb2de2cebcd4e574283be75cdc'
for p,h in f['hashes'].items():assert sha(Path(p))==h,p
tasks={c['id']:c for c in L(Path('C:/lcb09-next-prep/daily/tasks.json'))['tasks']}
order=[(m,j,i) for m,j in f['blocks'] for i in f['ids']]
assert sorted(p.name for p in (R/'runs').iterdir())==sorted(f'{m}-{j}-{i}' for m,j,i in order) and len(order)==60
log=(R/'run.out').read_text('utf8',errors='replace')
assert 'harness exception' not in log and 'moved unfinished' not in log and log.count('\nstarting ')+1==60
def outcome(p):
 s=p.read_text('utf8',errors='replace').strip().splitlines()[-1]
 return 1 if re.search(r'\d+ (failed|errors?)\b',s) else 0 if re.search(r'\d+ passed',s) else None
rows=[];last=0
for m,j,i in order:
 o=R/'runs'/f'{m}-{j}-{i}';r=L(o/'row.json');c=tasks[i];alias={'gemma':'gg26','qwen':'qw35'}[m]
 assert (r['model'],r['repeat'],r['id'])==(m,j,i) and r['started']>last and r['started']>f['time'];last=r['started']
 assert r['brief'] and sha(o/'brief.md')==r['brief_sha'] and 0<len((o/'brief.md').read_text('utf8').split())<400
 assert r['ps_rc']==0 and r['source_clean'] and not r['pi_scope'] and not r['scope']
 z=L(o/'response.json')['structuredContent'];assert z['status']==r['status'] and z['turns']==r['turns']
 ev=[json.loads(l) for l in Path(z['transcript_path']).read_text('utf8').splitlines()]
 assert any(x.get('event')=='start' and x['model']==alias and x['harness']=='v5' and x['context_budget']==30000 and x['max_turns']==30 for x in ev),(m,j,i)
 if r.get('proposal'):
  assert sha(o/'candidate.diff')==r['patch_sha']==z['patch_sha256']
  d=(o/'candidate.diff').read_text('utf8',errors='replace')
  new=sorted(set(re.findall(r'(?m)^\+\+\+ b/(.+?)\s*$',d)));old=sorted(set(re.findall(r'(?m)^--- a/(.+?)\s*$',d)))
  staged=sorted(subprocess.check_output(['git','diff','--cached','--name-only'],cwd=o/'score').decode().split())
  assert new and new==old==staged and set(staged)<=set(c['files']) and '/dev/null' not in d,(m,j,i)
  assert not any((o/'score'/x).is_symlink() for x in staged)
  for t in ('visible','hidden','full'):assert outcome(o/(t+'.log'))==r[t],(m,j,i,t)
 else:assert not z.get('patch_path') and not (o/'candidate.diff').exists()
 passed=bool(r.get('proposal') and r['visible']==r['hidden']==r['full']==0);assert passed==r['passed']
 q=collections.Counter()
 names={}
 for tag in ('pi','pi2'):
  if (o/(tag+'.log')).exists():
   for l in (o/(tag+'.log')).open(encoding='utf8'):
    e=json.loads(l)
    if e.get('type')=='tool_execution_end' and e.get('isError'):
     q['pi_grep_error' if e['toolName']=='grep' else 'pi_refused_'+e['toolName'] if 'Only BRIEF.md may be created' in json.dumps(e['result']) else 'pi_error_'+e['toolName']]+=1
 for g in (o/'data/proposals').glob('*/run-*.jsonl'):
  for l in g.read_text('utf8').splitlines():
   y=json.loads(l)
   for k in y.get('tool_calls') or []:names[k['id']]=k['function']['name']
   if y.get('role')=='tool':
    n=names.get(y['tool_call_id']);s=y['content']
    if n=='edit_file' and s.startswith(('ERROR','STOP','REFUSED')):
     q['edit_failed']+=1
     if 'already replaced this text' in s:q['edit_failed_already_replaced']+=1
    if s.startswith('REFUSED: Outside editable files'):q['refused_outside_scope']+=1
    if s.startswith('REFUSED: Test files'):q['refused_test_file']+=1
    if 'No net edit in an authorized file' in s:q['green_without_edit_refused']+=1
    if n=='grep' and s.startswith('ERROR'):q['ps_grep_error']+=1
 category='verified' if passed else 'wrong_fix' if r.get('proposal') else r['reason']
 rows.append(dict(model=m,repeat=j,index=c['index'],repo=c['repo'],passed=passed,category=category,delivery=r['delivery'],followup=bool(r.get('followup')),followup_reason=r.get('followup'),words=r['words'],status=r['status'],reason=r['reason'],turns=r['turns'],visible=r.get('visible'),hidden=r.get('hidden'),full=r.get('full'),seconds=r['seconds'],pi_seconds=r['pi_sec'],patchsmith_seconds=r['ps_sec'],counts=dict(q),row_sha256=sha(o/'row.json'),patch_sha=r.get('patch_sha')))
# servers
servers=[]
for p in sorted((R/'servers').glob('*.json'),key=lambda p:int(p.stem.split('-')[1])):
 s=L(p);m=p.stem.split('-')[0];assert s['argv']==f['argv'][m];x=s['models']['data'][0];assert x['meta']['n_ctx']==40960 and x['owned_by']=='basalt'
 if s['time']>f['time']:servers.append(m)
assert servers==['gemma','qwen','qwen','gemma']
def stats(x):
 n=sum(r['passed'] for r in x);t=sum(r['seconds'] for r in x)
 return dict(attempts=len(x),verified=n,categories=dict(collections.Counter(r['category'] for r in x)),
  done_claims=sum(r['status']=='done' for r in x),false_done=sum(r['status']=='done' and not r['passed'] for r in x),
  false_done_hidden_failed=sum(r['status']=='done' and r['hidden']!=0 for r in x),
  followups=sum(r['followup'] for r in x),followups_verified=sum(r['followup'] and r['passed'] for r in x),
  delivery=dict(collections.Counter(r['delivery'] for r in x)),counts=dict(sum((collections.Counter(r['counts']) for r in x),collections.Counter())),
  total_seconds=round(t,1),median_seconds=round(statistics.median(r['seconds'] for r in x),1),mean_seconds=round(t/len(x),1),seconds_per_verified=round(t/n,1))
S={m:dict(total=stats([r for r in rows if r['model']==m]),**{str(j):stats([r for r in rows if r['model']==m and r['repeat']==j]) for j in (1,2)}) for m in ('gemma','qwen')}
g,q=S['gemma'],S['qwen'];lead=g['total']['verified']-q['total']['verified'];leader='gemma' if lead>0 else 'qwen';other='qwen' if leader=='gemma' else 'gemma'
clear=abs(lead)>=4 and all(S[leader][j]['verified']>=S[other][j]['verified'] for j in '12')
default=leader if clear else min(S,key=lambda m:S[m]['total']['seconds_per_verified'])
rule=dict(lead=abs(lead),leader=leader if lead else None,clear_winner=clear,default_by_rule=default,decided_by='verified lead' if clear else 'attempt time per verified task',bar_12_of_15={m:{j:S[m][j]['verified']>=12 for j in '12'} for m in S})
grid={}
for r in rows:grid.setdefault(str(r['index']),dict(repo=r['repo']))[f"{r['model']}{r['repeat']}"]=r['category']
out=dict(freeze_sha256=sha(R/'freeze.json'),rule=f['rule'],outcome=rule,summary=S,grid=grid,attempts=rows,interrupted_scored_attempts=0)
(R/'results.json').write_text(json.dumps(out,indent=1),'utf8')
print('verified 60 rows, pins, patches, logs, transcripts, server settings')
print(json.dumps(rule));print(json.dumps(S,indent=1))
for k in sorted(grid,key=int):print(k,grid[k])
print(collections.Counter((r['model'],r['followup_reason'][:40],r['passed']) for r in rows if r['followup']))
