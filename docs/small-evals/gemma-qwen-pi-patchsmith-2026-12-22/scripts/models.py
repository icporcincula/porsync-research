"""Both models: Basalt 0.9.0, 40960 context, one slot, no drafting, same server limits. Start and stop the server."""
from fixture import *
import psutil,urllib.request,socket,contextlib
PORT=8211
URL=f'http://127.0.0.1:{PORT}'
BASALT=P('C:/basalt/bin/basalt-v0.9.0-windows-x64')
COMMON=['--max-context','40960','--spec','0','--reproducible']
MODELS={
 'gemma':dict(alias='gg26',name='Gemma 4 26B',engine=['--model','C:\\basalt\\models\\Gemma-4-26B-A4B-it-NVFP4-F8.basalt',*COMMON,'--expert-cache','2700','--diag-tier-frozen','--suffix-draft','0'],server=[]),
 # Engine flags from the Basalt 0.9.0 LiveCodeBench run; low effort is the daily Qwen baseline and the December 16 setting.
 'qwen':dict(alias='qw35',name='Qwen4 35B',engine=['--model','C:\\basalt\\models\\Qwen4-35B-A3B-NVFP4.basalt',*COMMON,'--expert-cache','7000','--adapt-swaps','0','--peer-adapt-swaps','0','--kv','int8','--ple-io','direct'],server=['--reasoning-effort','low']),
}
def get(path):
 with urllib.request.urlopen(URL+path,timeout=10) as f:return json.load(f)
def kill(p):
 if p.poll() is not None:return
 root=psutil.Process(p.pid)
 children=root.children(recursive=True)
 for child in reversed(children):
  with contextlib.suppress(psutil.NoSuchProcess):child.terminate()
 if p.poll() is None:p.terminate()
 p.wait(30);assert not psutil.wait_procs(children,timeout=60)[1],'child still running'
def healthy(model):
 check();m=get('/v1/models')['data']
 assert len(m)==1 and m[0]['id']==MODELS[model]['alias'] and m[0]['owned_by']=='basalt' and m[0]['status']['value']=='loaded' and m[0]['meta']['n_ctx']==40960
 for _ in range(60):
  if psutil.virtual_memory().available>1.5*2**30:return
  check();time.sleep(10)
 raise RuntimeError('low RAM')
def argv(model):
 z=MODELS[model]
 return [sys.executable,'-B',str(BASALT/'serve/server.py'),'--engine-bin',str(BASALT/'bin/basalt.exe'),*z['engine'],'--alias',z['alias'],'--host','127.0.0.1','--port',str(PORT),'--max-running','1','--thinking-loop-tokens','0','--answer-room','2048','--request-lines',*z['server']]
@contextlib.contextmanager
def serving(model,folder):
 check();assert not any((p.info['name'] or '').lower()=='basalt.exe' for p in psutil.process_iter(['name'])),'another Basalt is running'
 with socket.socket() as s:s.bind(('127.0.0.1',PORT))
 folder.mkdir(parents=True,exist_ok=True);stamp=f'{model}-{time.time_ns()}'
 e=env();e['PATH']='C:/Program Files/NVIDIA GPU Computing Toolkit/CUDA/v13.2/bin/x64;C:/Program Files/NVIDIA GPU Computing Toolkit/CUDA/v13.2/bin;'+e['PATH']
 with (folder/(stamp+'.log')).open('xb') as f:
  p=sp.Popen(argv(model),cwd=BASALT,env=e,stdout=f,stderr=sp.STDOUT,stdin=sp.DEVNULL)
  try:
   for _ in range(600):
    check();assert p.poll() is None,'server exited'
    with contextlib.suppress(OSError):
     if get('/health').get('loaded'):break
    time.sleep(1)
   else:raise RuntimeError('server startup')
   healthy(model);put(folder/(stamp+'.json'),dict(argv=argv(model),models=get('/v1/models'),props=get('/props'),time=time.time()))
   yield
  finally:kill(p)
