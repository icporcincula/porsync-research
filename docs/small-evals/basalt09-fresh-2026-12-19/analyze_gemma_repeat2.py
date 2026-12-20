import pathlib,csv,json,statistics,math
D=pathlib.Path(__file__).resolve().parent
r=list(csv.DictReader((D/'gemma-repeat2-scored175.csv').open()));s=json.loads((D/'gemma-repeat2-scored175.json').read_text())
assert len(r)==175 and [int(x['ordinal']) for x in r]==list(range(1,176))
assert all(x['model']=='gemma26' and x['repeat']=='2' and int(x['seed'])==20263219+int(x['ordinal']) for x in r)
assert sum(int(x['passed']) for x in r)==s['passed']==138 and s['pass_at_1']==138/175
for k,v in s['difficulty'].items():
 a=[x for x in r if x['difficulty']==k];assert len(a)==v['n'] and sum(int(x['passed']) for x in a)==v['passed']
assert [int(x['ordinal']) for x in r if x['code_present']=='0']==s['missing_code_ordinals']==[]
assert all(x['passed']=='0' for x in r if x['code_present']=='0')
assert all(x['draft_tokens']=='0' and x['final_present']=='1' for x in r)
assert all(int(x['reasoning_tokens'])+int(x['answer_tokens'])==int(x['completion_tokens']) for x in r)
assert sum(int(x['completion_tokens']) for x in r)==s['completed_request_tokens']
assert math.isclose(sum(float(x['seconds']) for x in r),s['completed_request_seconds'],abs_tol=1e-6)
assert math.isclose(statistics.median(int(x['completion_tokens'])/float(x['seconds']) for x in r),s['median_wall_tokens_s'])
assert statistics.median(float(x['server_decode_tokens_s']) for x in r)==s['median_decode_tokens_s']
assert s['total_saved']==sum(s['counts'].values())==710 and s['scored']==700 and not s['final1050_complete']
assert s['control_matches'] and s['checkpoint350_unchanged'] and s['frozen_sources_unchanged'] and s['old488_and_stop_unchanged']
assert s['generation_elapsed_seconds']>s['completed_request_seconds']
assert s['finish_counts']=={'stop':173,'length':2} and s['syntax_failures']==[106]
assert s['checkpoint525_unchanged']
print('Gemma repeat2:175 rows,138 passes, retained cap/syntax outcomes and arithmetic verified; final1050 pending.')
