"""One attempt: pi writes BRIEF.md, Patchsmith implements it, a fresh checkout is judged."""
from models import *
import asyncio
from handoff import deliver
prod=R/'product'
prompt=load(D/'prompt-templates.json')
RULES="\nUse the write tool for BRIEF.md. Never create a reproduction script. Describe verification without including a script. If you cannot write the file, return the complete Markdown brief starting with # BRIEF."
FOLLOWUP="{reason} Use the write tool now to create BRIEF.md in the repository root from what you already know. Include (a) a 3-6 step plan, (b) the exact files and functions to change, (c) pitfalls and edge cases, (d) how to verify. Keep it under 400 words and include no scripts. Do not investigate further."
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def command(cmd,cwd,e,tag,seconds):
 start=time.monotonic()
 with (cwd.parent/(tag+'.log')).open('xb') as f,(cwd.parent/(tag+'.err')).open('xb') as g:
  p=sp.Popen(cmd,cwd=cwd,stdout=f,stderr=g,env=e,stdin=sp.DEVNULL)
  try:
   while p.poll() is None:
    check()
    if time.monotonic()-start>seconds:return -99
    time.sleep(.4)
   return p.returncode
  finally:kill(p)
def snap(c,d):
 if c['id']!='toy':return snapshot(c,d)
 d.mkdir(parents=True)
 (d/'calc.py').write_text('def add(x, y):\n    return x - y\n')
 (d/'test_calc.py').write_text('from calc import add\ndef test_add():\n    assert add(3, 4) == 7\n')
 git(d,'init','-qb','main');git(d,'config','core.autocrlf','false');git(d,'add','-A');git(d,'-c','user.email=bench@example.invalid','-c','user.name=Bench','commit','-qm','Base')
def brief(model,c,o,r,extra=''):
 z=MODELS[model];d=o/'pi';snap(c,d);agent=o/'agent';agent.mkdir()
 cfg=load(D/'configs.json')['pi_provider'];cfg.update(baseUrl=URL+'/v1');cfg['models'][0].update(id=z['alias'],name=z['name'])
 put(agent/'models.json',dict(providers=dict(strata=cfg)))
 e=dict(env(),PI_CODING_AGENT_DIR=str(agent),PI_OFFLINE='1',PI_TELEMETRY='0');e['PATH']=str(R/'bin')+';'+e['PATH']
 cli=P(e['APPDATA'])/'npm/node_modules/@earendil-works/pi-coding-agent/dist/bundle/cli.js'
 base=['node',cli,'--mode','json','-p','--provider','strata','--model',z['alias'],'--no-context-files','--no-skills','--no-extensions','--session-dir',o/'session','--session-id','brief','--no-mcp','--no-prompt-templates','--tools','read,ls,grep,write','-e',R/'guard.ts']
 f=d/'BRIEF.md';t=time.monotonic()
 r['pi_rc']=command([*base,prompt['ORCH_PROMPT'].format(task=c['task'])+RULES+extra],d,e,'pi',1500)
 r['delivery']=deliver(d,o/'pi.log',c['files']) if r['pi_rc']==0 else None
 left=1500-(time.monotonic()-t)
 if r['pi_rc']==0 and not r['delivery'] and left>60:
  reason='You stopped before writing BRIEF.md.'
  if f.is_file() and not f.is_symlink():
   reason=f"BRIEF.md had {len(f.read_text('utf8').split())} words, so it was removed. It must have between 1 and 399 words.";f.replace(o/'brief-rejected.md')
  r['followup']=reason
  r['pi2_rc']=command([*base,FOLLOWUP.format(reason=reason)],d,e,'pi2',left)
  if r['pi2_rc']==0:r['delivery']=deliver(d,o/'pi2.log',c['files'])
 r['pi_sec']=round(time.monotonic()-t,2)
 changes=git(d,'status','--porcelain','-uall').decode().splitlines()
 r['pi_scope']=any(x!='?? BRIEF.md' for x in changes)
 if not r['delivery'] or changes!=['?? BRIEF.md'] or f.is_symlink() or not f.is_file():return False
 r.update(words=len(f.read_text('utf8').split()),brief_sha=sha(f))
 if not 0<r['words']<400:return False
 shutil.copyfile(f,o/'brief.md');return True
async def mcp():
 from mcp import ClientSession,StdioServerParameters
 from mcp.client.stdio import stdio_client
 d=P.cwd();o=d.parent
 params=StdioServerParameters(command=sys.executable,args=['-B',str(prod/'codex_mcp.py')],env=dict(os.environ),cwd=str(d))
 async with stdio_client(params) as streams:
  async with ClientSession(*streams) as session:
   await session.initialize()
   res=await session.call_tool('implement_task',dict(**load(o/'request.json'),workdir=str(d),brief_model='pi 1.9.0 / '+os.environ['PS_MODEL']))
   (o/'response.json').write_text(res.model_dump_json(),'utf8')
   assert not res.isError
def implement(model,c,o,r):
 a=MODELS[model]['alias'];d=o/'impl';snap(c,d);base=git(d,'rev-parse','HEAD')
 assert sha(o/'brief.md')==r['brief_sha']
 put(o/'request.json',dict(task=prompt['IMPL_PROMPT'].format(task=c['task'],brief=(o/'brief.md').read_text('utf8')),files=c['files']))
 cmd=f"{H} -B {R/'run_pytest.py'} -q --tb=short -W ignore::pytest.PytestRemovedIn10Warning "+' '.join(['--deselect='+x for x in c['deselect']]+c['visible_tests'])
 e=dict(env(),PS_STRICT_FILES='1',PS_ROUTER_MODE='local',PS_ENDPOINT=URL+'/v1',PS_MODEL=a,PS_HARNESS='v5',PS_EDITOR='native',PS_MAX_TURNS='30',PS_CTX_BUDGET='30000',PS_DATA_DIR=str(o/'data'),PS_TEST_COMMAND=cmd)
 t=time.monotonic();r['ps_rc']=command([sys.executable,'-B',R/'pipeline.py','mcp'],d,e,'ps',600);r['ps_sec']=round(time.monotonic()-t,2)
 r['source_clean']=git(d,'rev-parse','HEAD')==base and not git(d,'status','--porcelain')
 if r['ps_rc'] or not r['source_clean']:return False
 z=load(o/'response.json')['structuredContent'];r.update(status=z.get('status'),reason=z.get('stop_reason') or z.get('reason'),turns=z.get('turns'))
 for l in (o/'data/runs').glob('*.json'):
  y=load(l);assert y['model']==a and y['mode']=='propose' and y['executor']=='local'
 t=z.get('transcript_path')
 if t and P(t).exists():
  ev=[json.loads(l) for l in P(t).read_text('utf8').splitlines()]
  assert any(x.get('event')=='start' and x['model']==a and x['harness']=='v5' and x['context_budget']==30000 and x['max_turns']==30 for x in ev)
 if not z.get('patch_path'):return False
 p=P(z['patch_path']);f=o/'candidate.diff';shutil.copyfile(p,f);r['patch_sha']=sha(f);assert r['patch_sha']==z['patch_sha256']
 return True
def score(c,o,r):
 d=o/'score';snap(c,d);f=o/'candidate.diff'
 if sp.run(['git','apply','--check',f],cwd=d,capture_output=True).returncode:return False
 git(d,'apply','--index',str(f));changed=git(d,'diff','--cached','--name-only').decode().splitlines()
 r['scope']=not changed or not set(changed)<=set(c['files']) or any((d/x).is_symlink() for x in changed)
 if r['scope']:return False
 r['applied']=True;r['visible']=test(c,d,'visible',c['visible_tests'])
 if c['id']=='toy':return r['visible']==0
 overlay(c,d,c['hidden_tests'])
 r['hidden']=test(c,d,'hidden',c['hidden_tests']);r['full']=test(c,d,'full',['tests'])
 return r['hidden']==r['full']==r['visible']==0
def attempt(model,c,o,extra='',**row):
 """Return the row. An exception means the harness or server broke, not that the model failed."""
 healthy(model);o.mkdir(parents=True);t=time.monotonic()
 r=dict(model=model,id=c['id'],**row,started=time.time(),passed=False,scope=False)
 r['brief']=brief(model,c,o,r,extra)
 if r['brief']:
  r['proposal']=implement(model,c,o,r)
  if r['proposal']:
   ts=time.monotonic();r['passed']=score(c,o,r);r['judge_sec']=round(time.monotonic()-ts,2)
 r['seconds']=round(time.monotonic()-t,2);healthy(model);return r
if __name__=='__main__' and sys.argv[1]=='mcp':asyncio.run(mcp())
