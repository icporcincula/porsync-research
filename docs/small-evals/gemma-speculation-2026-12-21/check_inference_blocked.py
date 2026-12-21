"""Offline reduced accounting only; never executes generated code or a model."""
import hashlib, json, math, statistics
from collections import Counter, defaultdict
from pathlib import Path

root=Path(__file__).resolve().parent
x=json.loads((root/'inference-blocked.json').read_text())
s=x['status']; rows=x['rows']
assert s['state']=='inference_complete_scoring_blocked_new_STOP'
assert s['inference_complete']==s['planned']==len(rows)==96
assert s['candidate_scored']==0 and not s['quality_results_available']
assert s['new_STOP_preserved'] and not s['scoring_relaunch_permitted']
assert s['control_runs_started']==1 and s['control_output_exact_per_problem']
assert s['control_output_pass_vector']==[True,False,False] and not s['control_ok_receipt']
assert s['original_and_recycled_creation_times_differ'] and s['recycled_process_name']=='wsl.exe'
assert s['measurement_err_empty'] and s['original_driver_exited'] and s['permanent_guards_unchanged']
assert s['exact_final_only_extraction_verified']==s['quiet_shutdown_receipts_verified']==96
assert s['scored_retries']==s['diagnostic_replays']==0 and s['synthetic_smokes_excluded']==3
assert not s['defaults_changed'] and s['E39_followup']=='unresolved'
assert len({(r['problem'],r['repeat'],r['arm']) for r in rows})==96
assert set(r['problem'] for r in rows)==set(range(1,25))
assert len(x['population'])==6 and sum(x['population'].values())==175
groups=defaultdict(list)
for r in rows:
    groups[r['problem']].append(r)
    assert r['inference_state']=='complete' and r['judge_state']=='not_started' and r['verified'] is None
    assert r['delivered'] and r['extractable'] and r['syntax_valid'] and r['finish_reason']=='stop'
    assert r['draft_proposed']-r['draft_accepted']==r['draft_rejected']>=0
    assert r['memory_samples']>0 and r['min_free_ram_bytes']>0 and r['peak_device_gpu_mib']>0
    assert r['operational_seconds']>=r['request_seconds']+r['startup_seconds']>0
    assert math.isclose(r['wall_completion_tokens_s'],r['completion_tokens']/r['request_seconds'])
    assert 0<=r['reasoning_tokens']<=r['completion_tokens'] and not r['throughput_warning']
    if r['arm']=='off': assert r['draft_proposed']==r['draft_accepted']==0
    else: assert r['arm']=='on' and r['draft_proposed']>=r['draft_accepted']>0
assert all({(r['repeat'],r['arm']) for r in g}=={(1,'off'),(1,'on'),(2,'off'),(2,'on')} for g in groups.values())
assert all(len({r['stratum'] for r in g})==1 for g in groups.values())
assert Counter(g[0]['stratum'] for g in groups.values())==Counter({k:4 for k in x['population']})
for arm in ['off','on']:
    rs=[r for r in rows if r['arm']==arm]; a=x['summary'][arm]
    assert a['attempts']==a['delivered']==a['extractable']==48
    assert a['syntax_failures']==a['inference_failures']==a['candidate_scored']==0 and a['verified'] is None
    for key in ['completion_tokens','memory_samples','draft_proposed','draft_accepted','draft_rejected']:
        assert a[key]==sum(r[key] for r in rs)
    assert a['finish_reasons']=={'stop':48} and a['throughput_warnings']==0
    assert a['min_free_ram_bytes']==min(r['min_free_ram_bytes'] for r in rs)
    assert a['peak_owned_rss_bytes']==max(r['peak_owned_rss_bytes'] for r in rs)
    assert a['peak_device_gpu_mib']==max(r['peak_device_gpu_mib'] for r in rs)
    for key in ['startup_seconds','request_seconds','operational_seconds','wall_completion_tokens_s','engine_decode_tokens_s']:
        v=[r[key] for r in rs]
        assert math.isclose(a[key]['median'],statistics.median(v))
        assert math.isclose(a[key]['p90'],sorted(v)[math.ceil(.9*len(v))-1])
        if key.endswith('_seconds'): assert math.isclose(a[key]['total'],sum(v))
p=json.loads((root/'inference-blocked-provenance.json').read_text())
assert len(p['private_artifact_hashes'])==s['all_96_private_artifacts_verified']==1056
assert len({h['path_sha256'] for h in p['private_artifact_hashes']})==1056
assert hashlib.sha256((root/'analyze.py').read_bytes()).hexdigest()==p['original_source_sha256']['analyze.py']
assert p['original_source_sha256']['STOP']==s['new_STOP_sha256']
print('96 complete inference rows; zero candidate scores; control output matches; binding new STOP. Reduced accounting passed.')
