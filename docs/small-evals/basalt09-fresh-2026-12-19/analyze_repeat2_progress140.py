import pathlib,json,csv,math
D=pathlib.Path(__file__).resolve().parent
s=json.loads((D/'recovery-interruptions-20261220.json').read_text());r=list(csv.DictReader((D/'repeat2-progress140.csv').open()))
assert len(r)==140 and [int(x['ordinal']) for x in r]==list(range(1,141))
assert s['total_saved']==sum(s['counts'].values())==490 and s['scored']==350
assert all(int(x['repeat'])==2 and int(x['seed'])==20263219+int(x['ordinal']) for x in r)
assert sum(int(x['completion_tokens']) for x in r)==s['r2_completed_request_tokens']
assert math.isclose(sum(float(x['seconds']) for x in r),s['r2_completed_request_seconds'],abs_tol=1e-6)
assert all(int(x['answer_tokens'])+int(x['reasoning_tokens'])==int(x['completion_tokens']) for x in r)
assert all(x['draft_tokens']=='0' and x['final_present']=='1' for x in r)
assert [int(x['ordinal']) for x in r if x['code_present']=='0']==s['r2_missing_code_ordinals']==[65,100,105]
assert [(x['ordinal'],x['seed'],x['saved_answers']) for x in s['interruptions']]==[(97,20263316,0),(100,20263319,0)]
assert s['checkpoint350_unchanged'] and s['frozen_sources_unchanged'] and s['old488_and_stop_unchanged'] and s['no_fresh_stop']
print('Repeat2 progress140 and interruption accounting passed; unscored, final1050 pending.')
