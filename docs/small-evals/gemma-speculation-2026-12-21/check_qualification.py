"""Offline consistency check of reduced smoke status; no inference or scoring."""
import json
from pathlib import Path
s = json.loads(Path(__file__).with_name('qualification-stop.json').read_text())
assert s['state'] == 'paused_unexpected_STOP'
assert s['bounded_smoke_requests'] == 1 and s['smoke_off_completed']
assert not s['smoke_on_started'] and s['measured_attempts'] == 0
assert not s['measurement_frozen'] and s['planned_measurements'] == 96
d = s['actual_off_drafts']
assert d['proposed'] == d['accepted'] == d['rejected'] == 0
assert d['rejected'] == d['proposed'] - d['accepted']
assert s['effective_off'] == dict(context=40960, cache=2700, thinking=24576, output=32768, answer_room=8192)
assert s['stop_preserved'] and s['permanent_guards_verified']
assert not s['engine_processes_at_review'] and not s['defaults_changed']
assert s['gg_attempts'] == 0 and s['wider_2x2'] == 'unrun'
print('One excluded off smoke; zero scored measurements; unexpected STOP retained; on unqualified.')
