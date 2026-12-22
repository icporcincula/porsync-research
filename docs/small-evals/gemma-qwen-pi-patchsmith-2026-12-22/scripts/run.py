"""freeze | smoke | run. The run skips finished rows, so launching it again resumes it."""
from pipeline import *
from gate import matrix
BLOCKS=[['gemma',1],['qwen',1],['qwen',2],['gemma',2]]
RULE=dict(
 question='Which model should be the default for pi + Patchsmith?',
 primary='Verified tasks out of 30 per model (15 tasks, 2 repeats): visible, hidden and full tests all pass on a fresh checkout and only named files change.',
 clear_winner='A model is the default if it leads by at least 4 of 30 and is not behind in either repeat.',
 otherwise='The models count as level on quality, and the one with less total attempt time per verified task is the default.',
 also_reported='Whether each model reaches the earlier bar of 12 of 15 in each repeat.',
 failures='Timeouts, missing briefs, Patchsmith errors, unapplicable patches and out-of-scope changes count as failures. No scored retries.',
 infrastructure='An attempt with no row (process killed, server or harness exception) is moved to interrupted/ and run again from zero. Two harness exceptions on one attempt stop the run for review.',
 known_bias='The 15 tasks were used before, and the three fixes were chosen after reading Gemma failures on them.')
def freeze():
 m=matrix();ids=load(P('C:/gg1222-v2/freeze.json'))['ids'];assert len(ids)==15 and sorted(ids)==sorted(i for i,z in m.items() if z['eligible'])
 for x in MODELS:
  for y in ('','-followup'):assert load(R/f'smoke/{x}{y}/result.json')['passed']
  assert load(R/f'smoke/{x}-followup/result.json').get('followup')
 pins=[R/x for x in ['handoff.py','models.py','fixture.py','guard.ts','pipeline.py','gate.py','run.py','launch.py','run_pytest.py','matrix.json','bin/rg.exe','product/brief.md']]+[D/x for x in ['tasks.json','prompt-templates.json','configs.json']]+sorted(prod.rglob('*.py'))+[H,P(os.environ['APPDATA'])/'npm/node_modules/@earendil-works/pi-coding-agent/dist/bundle/cli.js',BASALT/'bin/basalt.exe',BASALT/'serve/server.py']
 with (R/'freeze.json').open('x') as g:json.dump(dict(rule=RULE,ids=ids,blocks=BLOCKS,patchsmith=(R/'revision.txt').read_text().strip(),argv={x:argv(x) for x in MODELS},hashes={str(p):sha(p) for p in pins},time=time.time()),g,indent=1)
 print('frozen',len(pins),'pins')
def pins(f):
 for p,h in f['hashes'].items():assert sha(P(p))==h,p
def aside(o):
 if o.exists():
  q=R/'interrupted'/f'{o.name}-{time.time_ns()}';q.parent.mkdir(exist_ok=True);o.replace(q);print('moved unfinished attempt to',q,flush=True)
def smoke():
 toy=dict(id='toy',task='Fix add(3,4) returning -1 instead of 7. Change only calc.py. Do not change tests.',files=['calc.py'],visible_tests=['test_calc.py'],deselect=[])
 for m in MODELS:
  with serving(m,R/'servers'):
   for tag,extra in (('',''),('-followup','\nFor this turn only: do not write BRIEF.md yet. Read calc.py with grep, then reply with the single word READY.')):
    o=R/'smoke'/(m+tag);aside(o);r=attempt(m,toy,o,extra);put(o/'result.json',r);print(r,flush=True)
def run():
 f=load(R/'freeze.json');pins(f)
 for m,j in f['blocks']:
  todo=[i for i in f['ids'] if not (R/'runs'/f'{m}-{j}-{i}'/'row.json').exists()]
  if not todo:continue
  with serving(m,R/'servers'):
   for i in todo:
    o=R/'runs'/f'{m}-{j}-{i}'
    for n in (1,2):
     aside(o);print('starting',m,j,i,time.ctime(),flush=True)
     try:r=attempt(m,tasks[i],o,repeat=j);break
     except Exception as x:
      print('harness exception',type(x).__name__,x,flush=True)
      if n==2:raise
      healthy(m)
    put(o/'row.json',r);print(json.dumps(r),flush=True)
 pins(f);(R/'DONE').touch();print('DONE',time.ctime(),flush=True)
if __name__=='__main__':
 lock=(R/'run.lock').open('a+')
 import msvcrt;msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
 dict(freeze=freeze,smoke=smoke,run=run)[sys.argv[1]]()
