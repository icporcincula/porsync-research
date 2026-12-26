import json, statistics
from pathlib import Path
data=json.loads(Path(__file__).with_name('results.json').read_bytes())
for arm, rows in data.items():
    assert len(rows)==34
    good=[s for kind,label,s,t,hit in rows if label=='good']
    bad=[s for kind,label,s,t,hit in rows if label=='bad']
    assert len(good)==13 and len(bad)==16
    good=[s for s in good if s is not None]
    bad=[s for s in bad if s is not None]
    print('scored good/bad',len(good),len(bad),'invalid',sum(r[2] is None for r in rows))
    auc=statistics.mean((g>b)+0.5*(g==b) for g in good for b in bad)
    hits=[sum(hit for k,l,s,t,hit in rows if k==kind and l=='bad') for kind in ['still','sheet']]
    print(arm, 'hits',hits,'AUC',round(auc,3),'median seconds',statistics.median(r[3] for r in rows),
          'scores >=90 bad/good',sum(s>=90 for s in bad),sum(s>=90 for s in good))
