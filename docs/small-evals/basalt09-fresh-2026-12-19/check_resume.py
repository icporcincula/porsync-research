import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'resume-v2.json').read_text())
assert 0<x['completed_at_snapshot']<=1050 and x['scored']==0
assert x['profile']['gemma']['total_experts']==3840
assert x['profile']['gemma']['fixed_experts']==2700
assert x['profile']['qwen']['fixed_experts']==7000
assert 24000<=x['effective_gemma']['thinking_budget']<=24576
assert not x['quality_comparison_available'] and x['prior_attempts_included']==0
print('Corrected profile; generation verified; scoring and comparison pending.')
