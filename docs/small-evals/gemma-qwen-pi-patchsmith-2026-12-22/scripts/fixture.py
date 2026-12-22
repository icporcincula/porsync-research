from pathlib import Path as P
import subprocess as sp,json,os,sys,tarfile,io,time,hashlib,shutil,concurrent.futures as cf
R=P(__file__).resolve().parent
T=P.home()/'<private-workspace>/tmp'
B=T/'ps-bench'
H=B/'histenv/Scripts/python.exe'
D=P('C:/lcb09-next-prep/daily')
def load(p):return json.loads(p.read_text('utf8'))
def put(p,x):p.write_text(json.dumps(x,indent=1),'utf8')
tasks={c['id']:c for c in load(D/'tasks.json')['tasks']}
def check():
 if (R/'STOP').exists() or P('C:/gg1222/STOP').exists():raise SystemExit('STOP')
def env():
 return dict({k:v for k,v in os.environ.items() if k.upper() in 'PATH USERPROFILE SYSTEMROOT WINDIR HOMEDRIVE HOMEPATH APPDATA LOCALAPPDATA PROGRAMDATA COMSPEC PATHEXT TEMP TMP PROGRAMFILES PROGRAMFILES(X86) COMMONPROGRAMFILES SYSTEMDRIVE NUMBER_OF_PROCESSORS PROCESSOR_ARCHITECTURE OS'.split()},PYTEST_DISABLE_PLUGIN_AUTOLOAD='1',PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1',PYTHONIOENCODING='utf8',NO_COLOR='1',TERM='dumb',OPENBLAS_NUM_THREADS='1')
def git(d,*args):return sp.check_output(['git','-c','core.autocrlf=false',*args],cwd=d,env=env())
def mirror(c,*args):return git(B/'mirrors'/(c['repo']+'.git'),*args)
def snapshot(c,d,init=True):
 d.mkdir(parents=True)
 with tarfile.open(fileobj=io.BytesIO(mirror(c,'archive',c['parent']))) as t:t.extractall(d,filter='data')
 if init:
  git(d,'init','-qb','main');git(d,'config','core.autocrlf','false');git(d,'add','-A');git(d,'-c','user.email=bench@example.invalid','-c','user.name=Bench','commit','-qm','Base')
def overlay(c,d,files):
 for f in files:
  (d/f).parent.mkdir(exist_ok=True,parents=True);(d/f).write_bytes(mirror(c,'show',c['merge']+':'+f))
def test(c,d,tag,targets,skip=True):
 check()
 args=['--deselect='+s for s in c['deselect']] if skip else []
 with (d.parent/(tag+'.log')).open('xb') as f:
  try:return sp.run([H,'-B',R/'run_pytest.py','-q','--tb=short','-rfE','-W','ignore::pytest.PytestRemovedIn10Warning',*args,*targets],cwd=d,env=env(),stdout=f,stderr=sp.STDOUT,timeout=300).returncode
  except sp.TimeoutExpired:return -99
def qualify(c):
 check();p=R/'qual'/c['id'];r={}
 for ref in (False,True):
  k='ref' if ref else 'base';d=p/k;snapshot(c,d,False)
  if ref:overlay(c,d,c['files'])
  r[k+'Visible']=test(c,d,k+'Visible',c['visible_tests'])
  r[k+'Full']=test(c,d,k+'Full',['tests'])
  if c['deselect']:r[k+'Env']=test(c,d,k+'Env',['tests'],False)
  overlay(c,d,c['hidden_tests'])
  r[k+'Hidden']=test(c,d,k+'Hidden',c['hidden_tests'])
  if ref:r['refCombined']=test(c,d,'refCombined',['tests'])
 put(p/'result.json',r);print(c['id'],r,flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3) as pool:list(pool.map(qualify,tasks.values()))
