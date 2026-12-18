"""Offline reduced evidence analysis; no model, private source or network needed."""
import json,collections,statistics,math
from pathlib import Path
p=Path(__file__).parent
rows=json.loads((p/'followup-rows.json').read_text());calls=json.loads((p/'followup-audit.json').read_text());result={'arms':{},'paired':{}}
for arm in ('stock','generated','verified'):
 rs=[r for r in rows if r['arm']==arm];cs=[c for c in calls if c['arm']==arm];done=[r for r in rs if r['status']=='done']
 result['arms'][arm]={'scheduled':12,'observed':len(rs),'C':sum(r['C'] for r in rs),'R':sum(r['R'] for r in rs),'T':sum(r['T'] for r in rs),'statuses':dict(collections.Counter(r['status'] for r in rs)),'reasons':dict(collections.Counter(r['reason'] for r in rs)),'candidate_false_completion':sum(not r['C'] for r in done),'returned_false_completion':sum(not r['R'] for r in done),'done_denominator':len(done),'equal_bytes':sum(r['returned_equals_candidate'] for r in rs),'requests':sum(r['requests'] for r in rs),'usage_coverage':sum(r['usage_coverage'] for r in rs),'prompt_tokens':sum(r['prompt_tokens'] for r in rs),'completion_tokens':sum(r['completion_tokens'] for r in rs),'cached_tokens':sum(r['cached_tokens'] for r in rs),'request_seconds':sum(r['request_seconds'] for r in rs),'slot_seconds':sum(r['slot_seconds'] for r in rs),'retries':sum(r['retries'] for r in rs),'corrections':sum(r['corrections'] for r in rs),'roles':dict(collections.Counter(c['role'] for c in cs)),'audit':dict(collections.Counter('/'.join(str(c[k]) for k in ('role','case_attempt','owner','disposition')) for c in cs if c['role']!='other')),'accepted_generation_owner':dict(collections.Counter(c['owner'] for c in cs if c['role']=='generation' and c['accepted'])),'prediction_agreement':dict(collections.Counter(str(c['agreement']) for c in cs if c['role']=='prediction')),'disagreement_tasks':len(set(c['task'] for c in cs if c['agreement'] is False))}
for a,b in [('verified','generated'),('verified','stock'),('generated','stock')]:
 pairs=[(next(r for r in rows if r['task']==t and r['arm']==a),next(r for r in rows if r['task']==t and r['arm']==b)) for t in range(1,13)]
 d={'complete_pairs':12,'missing_pairs':0,'cost_differences':{k:{'n':12,'median':statistics.median(x[k]-y[k] for x,y in pairs)} for k in ('slot_seconds','request_seconds','requests','prompt_tokens','completion_tokens')}}
 for k in ('T','C','R'):
  both=sum(x[k] and y[k] for x,y in pairs);ao=sum(x[k] and not y[k] for x,y in pairs);bo=sum(y[k] and not x[k] for x,y in pairs);n=ao+bo
  d[k]={'both':both,'A_only':ao,'B_only':bo,'neither':12-both-ao-bo,'difference':(ao-bo)/12,'mcnemar_exact_p':min(1,2*sum(math.comb(n,i) for i in range(min(ao,bo)+1))/2**n) if n else 1}
 result['paired'][a+'-minus-'+b]=d
print(json.dumps(result,indent=2))
