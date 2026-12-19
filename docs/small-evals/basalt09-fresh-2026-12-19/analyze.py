"""Offline startup accounting; no private inputs or model calls."""
import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'startup.json').read_text())
assert x['completed_generations']==x['scored_generations']==0
assert not x['quality_comparison_available']
assert x['planned_problems']*x['planned_repeats']*x['planned_models']==1050
assert x['previous_study']['included_in_fresh_results']==0
assert x['state']=='paused_startup_incompatibility'
print('0/1050 generations; 0 scores; paused startup; no comparison result.')
