"""Run `run.py <mode>` outside any agent session (from a scheduled task). Appends to <mode>.out."""
import json,os,sys,subprocess as sp
from pathlib import Path
R=Path(__file__).resolve().parent
os.environ.update(json.loads((R/'env.json').read_text('utf8')))
with (R/f'{sys.argv[1]}.out').open('ab') as f:
 raise SystemExit(sp.Popen([sys.executable.replace('pythonw','python'),'-B',str(R/'run.py'),sys.argv[1]],cwd=R,stdout=f,stderr=sp.STDOUT,stdin=sp.DEVNULL,creationflags=sp.CREATE_NO_WINDOW).wait())
