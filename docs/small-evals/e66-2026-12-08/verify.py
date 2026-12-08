"""Offline identity and descriptive accounting checks; no inference/rescoring."""
from pathlib import Path
import hashlib
import json

base = Path(__file__).resolve().parent
provenance = json.loads((base / 'provenance.json').read_text(encoding='utf-8'))
for item in provenance['released_files']:
    assert hashlib.sha256((base / item['path']).read_bytes()).hexdigest() == item['sha256'], item['path']
c = json.loads((base / 'collection-counts.json').read_text(encoding='utf-8'))
assert c['status'] == 'stopped_by_user' and c['claim'] == 'no_comparative_claim'
assert len(c['cells']) == 7 and all(x['rows'] == 32 for x in c['cells'])
assert sum(x['rows'] for x in c['cells']) == c['recorded_original_rows'] == 224
assert c['freehand_recorded_rows'] == sum(x['rows'] for x in c['cells'] if x['effective_harness'] == 'freehand') == 96
assert c['patchsmith_base_recorded_rows'] == sum(x['rows'] for x in c['cells'] if x['effective_harness'] == 'patchsmith_base') == 128
assert c['patchsmith_v5_recorded_rows'] == 0
assert c['planned_original_rows'] == c['recorded_original_rows'] + c['missing_original_rows'] == 256
assert c['missing_cell'] == {'model': 'inkling', 'harness': 'freehand', 'repeat': 2, 'rows': 32}
assert c['restart_timeout_s'] == 400
print(f"PASS: {len(provenance['released_files'])} selected file hashes; 224/256 original rows, 96 FreeHand, 128 base Patchsmith, 0 v5. No comparison or rescoring.")
