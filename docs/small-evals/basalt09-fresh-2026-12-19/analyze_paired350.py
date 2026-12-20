import csv,json,statistics,pathlib
R=pathlib.Path(__file__).resolve().parent
rows=list(csv.DictReader((R/'paired350.csv').open()));s=json.loads((R/'paired350-review.json').read_text(encoding='utf8'))
assert len(rows)==350 and len({(x['model'],x['repeat'],x['ordinal']) for x in rows})==350
v={}
for model,expected in [('gemma26',136),('qwen4',102)]:
 a=[x for x in rows if x['model']==model];b=s['blocks'][model]
 assert len(a)==175 and {int(x['ordinal']) for x in a}==set(range(1,176))
 assert all(x['repeat']=='1' and int(x['seed'])==20262219+int(x['ordinal']) for x in a)
 assert sum(int(x['passed']) for x in a)==expected==b['passed']
 for d,z in b['difficulty'].items():
  dd=[x for x in a if x['difficulty']==d];assert len(dd)==z['n'] and sum(int(x['passed']) for x in dd)==z['passed']
 assert sum(int(x['completion_tokens']) for x in a)==b['total_tokens']
 assert sum(int(x['reasoning_tokens']) for x in a)==b['reasoning_tokens_total']
 assert all(int(x['answer_tokens'])+int(x['reasoning_tokens'])==int(x['completion_tokens']) for x in a)
 assert all(x['code_present']=='1' and x['final_present']=='1' and x['draft_tokens']=='0' for x in a)
 assert sum(x['finish']=='length' for x in a)==b['finish_counts'].get('length',0)
 assert abs(sum(float(x['seconds']) for x in a)/3600-b['wall_hours'])<0.0001
 assert abs(statistics.median(float(x['completion_tokens_per_wall_second']) for x in a)-b['median_wall_tokens_s'])<0.0001
 v[model]={int(x['ordinal']):int(x['passed']) for x in a}
g,q=v['gemma26'],v['qwen4'];o={'both':sum(g[i] and q[i] for i in g),'gemma_only':sum(g[i] and not q[i] for i in g),'qwen_only':sum(q[i] and not g[i] for i in g),'neither':sum(not g[i] and not q[i] for i in g)}
assert o==s['paired_overlap'] and sum(o.values())==175
assert not s['final1050_complete']
print('Paired350 arithmetic passed; Gemma136, Qwen102; overlap98/38/4/35. Final1050 pending.')
