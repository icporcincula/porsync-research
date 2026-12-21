"""Offline arithmetic only. Run beside closeout875.csv; no private inputs required."""
import csv,json,pathlib,collections,statistics,random,math
R=pathlib.Path(__file__).resolve().parent
rows=list(csv.DictReader((R/'closeout875.csv').open(encoding='utf8')))
assert len(rows)==875 and len({(x['model'],x['repeat'],x['ordinal']) for x in rows})==875
blocks={};v={}
for model,rep in [('gemma26',1),('qwen4',1),('qwen4',2),('gemma26',2),('gemma26',3)]:
 a=[x for x in rows if x['model']==model and int(x['repeat'])==rep];assert len(a)==175 and {int(x['ordinal']) for x in a}==set(range(1,176))
 assert all(int(x['seed'])==20261219+1000*rep+int(x['ordinal']) and int(x['draft_tokens'])==0 and int(x['passed']) in [0,1] and float(x['seconds'])>0 and int(x['completion_tokens'])==int(x['reasoning_tokens'])+int(x['answer_tokens']) for x in a)
 v[model,rep]={int(x['ordinal']):int(x['passed']) for x in a}
 blocks[f'{model}_r{rep}']=dict(passed=sum(int(x['passed']) for x in a),difficulty={d:dict(n=sum(x['difficulty']==d for x in a),passed=sum(int(x['passed']) for x in a if x['difficulty']==d)) for d in ['easy','medium','hard']},seconds=sum(float(x['seconds']) for x in a),tokens=sum(int(x['completion_tokens']) for x in a),median_wall_tokens_s=statistics.median(int(x['completion_tokens'])/float(x['seconds']) for x in a),median_decode_tokens_s=statistics.median(float(x['server_decode_tokens_s']) for x in a),finish_counts=dict(collections.Counter(x['finish'] for x in a)),missing_code=[int(x['ordinal']) for x in a if x['code_present']=='0'])
def overlap(g,q):return dict(both=sum(g[i] and q[i] for i in g),gemma_only=sum(g[i] and not q[i] for i in g),qwen_only=sum(q[i] and not g[i] for i in g),neither=sum(not g[i] and not q[i] for i in g))
def mcnemar(o):
 b,c=o['gemma_only'],o['qwen_only'];n=b+c
 return min(1,2*sum(math.comb(n,k) for k in range(min(b,c)+1))/2**n) if n else 1
paired={}
for rep in [1,2]:
 o=overlap(v['gemma26',rep],v['qwen4',rep]);paired[str(rep)]=dict(overlap=o,exact_mcnemar_p=mcnemar(o))
g={i:sum(v['gemma26',r][i] for r in [1,2]) for i in range(1,176)};q={i:sum(v['qwen4',r][i] for r in [1,2]) for i in range(1,176)}
diff=[(g[i]-q[i])/2 for i in g];effect=statistics.mean(diff)
rng=random.Random(1);boot=sorted(sum(rng.choices(diff,k=175))/175 for _ in range(10000))
rng=random.Random(1);extreme=sum(abs(sum(x*rng.choice([-1,1]) for x in diff)/175)>=abs(effect)-1e-12 for _ in range(10000))
out=dict(scope='Descriptive after post-results shortening; 175 paired problem clusters, two repeats, 700 primary attempts. Gemma R3 supplementary only.',blocks=blocks,paired_repeats=paired,primary=dict(gemma_passed=sum(g.values()),qwen_passed=sum(q.values()),attempts_per_model=350,gemma_mean_pass_at_1=sum(g.values())/350,qwen_mean_pass_at_1=sum(q.values())/350,difference=effect,problem_cluster_bootstrap_95=[boot[249],boot[9749]],resamples=10000,seed=1,within_problem_model_swap_p=(extreme+1)/10001,difficulty={d:{m:sum(int(x['passed']) for x in rows if x['model']==m and int(x['repeat'])<=2 and x['difficulty']==d) for m in ['gemma26','qwen4']} for d in ['easy','medium','hard']},overlap_at_least_one=overlap({i:int(g[i]>=1) for i in g},{i:int(q[i]>=1) for i in q}),overlap_both_repeats=overlap({i:int(g[i]==2) for i in g},{i:int(q[i]==2) for i in q})))
encoded=json.dumps(out,indent=2)+'\n'
if (R/'closeout875-analysis.json').exists():assert json.loads((R/'closeout875-analysis.json').read_text(encoding='utf8'))==out
else:(R/'closeout875-analysis.json').write_text(encoded,encoding='utf8')
print(encoded)
