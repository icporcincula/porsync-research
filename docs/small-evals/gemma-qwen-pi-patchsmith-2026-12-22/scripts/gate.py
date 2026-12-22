from fixture import *
import re
def fails(f):return sorted(l.split(' - ')[0].replace('\\','/') for l in f.read_text('utf8',errors='replace').splitlines() if l.startswith(('FAILED ','ERROR ')))
def matrix():
 out={}
 for i,c in tasks.items():
  p=P('C:/gg1222/qual')/i
  if not (p/'result.json').exists():continue
  z=load(p/'result.json');a=fails(p/'baseEnv.log') if c['deselect'] else [];b=fails(p/'refEnv.log') if c['deselect'] else []
  hidden=fails(p/'baseHidden.log')
  ok=all(z[k]==0 for k in ('baseVisible','baseFull','refVisible','refFull','refHidden','refCombined')) and z['baseHidden']==1 and bool(hidden) and a==b
  out[i]=dict(eligible=ok,results=z,env_match=a==b,env_count=len(a),regression=hidden)
 return out
if __name__=='__main__':
 m=matrix()
 for i,x in m.items():print(i,x['eligible'],x['env_match'],x['regression'][0][:89] if x['regression'] else '-',tasks[i]['task'].splitlines()[0][:75])
 print(len(m),sum(x['eligible'] for x in m.values()))
