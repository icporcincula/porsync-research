import json
from pathlib import Path
r=Path(__file__).resolve().parent
s=json.loads((r/'resume-status.json').read_text())
assert s['planned_attempts']==96 and 0<=s['completed_at_snapshot']<=96
assert s['offline_tests_passed']==16 and s['smokes_excluded']==3
assert s['original_stop_archived_once'] and s['any_new_stop_binds'] and s['permanent_guards_unchanged']
a,b=s['qualification'];assert [a['arm'],b['arm']]==['off','on']
assert a['effective']==b['effective'] and a['effective']['cache']==2700
assert a['drafts']['proposed']==a['drafts']['accepted']==0
assert b['drafts']['proposed']==667 and b['drafts']['accepted']==581
assert b['drafts']['rejected']==b['drafts']['proposed']-b['drafts']['accepted']
print('Matched qualification and ongoing96-attempt accounting verified; no accuracy result yet')
