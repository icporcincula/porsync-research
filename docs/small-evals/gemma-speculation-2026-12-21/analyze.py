"""Frozen offline stratified problem-cluster analysis of verified reduced rows."""
import json, random, statistics
from collections import defaultdict
from pathlib import Path

def analysis(rows, population, draws=10000):
    assert len(rows)==96
    assert len({(r['problem'],r['repeat'],r['arm']) for r in rows})==96
    groups=defaultdict(lambda:defaultdict(list))
    for r in rows:groups[r['stratum']][r['problem']].append(r)
    assert len(groups)==6 and all(len(g)==4 for g in groups.values())
    assert all(len(x)==4 for g in groups.values() for x in g.values())
    def metric(sample, weighted):
        total=sum(population.values()) if weighted else len(groups)
        arms={}
        for arm in ['off','on']:
            correct=delivered=seconds=0
            for stratum,rs in sample.items():
                a=[r for r in rs if r['arm']==arm]
                weight=(population[stratum] if weighted else 1)/total
                correct+=weight*sum(r['verified'] for r in a)/len(a)
                delivered+=weight*sum(r['delivered'] for r in a)/len(a)
                seconds+=weight*sum(r['operational_seconds'] for r in a)/len(a)
            arms[arm]=dict(pass_rate=correct,delivery_rate=delivered,verified_hour=correct*3600/seconds)
        return dict(pass_difference=arms['on']['pass_rate']-arms['off']['pass_rate'],
                    delivery_difference=arms['on']['delivery_rate']-arms['off']['delivery_rate'],
                    verified_hour_ratio=arms['on']['verified_hour']/arms['off']['verified_hour'] if arms['off']['verified_hour'] else None,arms=arms)
    original={s:[r for rs in g.values() for r in rs] for s,g in groups.items()}
    result={}
    for weighted in [False,True]:
        point=metric(original,weighted);rng=random.Random(20261222);boot=[]
        for _ in range(draws):
            sample={s:[r for p in rng.choices(list(g),k=len(g)) for r in g[p]] for s,g in groups.items()}
            boot.append(metric(sample,weighted))
        intervals={}
        for key in ['pass_difference','delivery_difference','verified_hour_ratio']:
            values=[b[key] for b in boot];undefined=sum(v is None for v in values)
            values=sorted(v for v in values if v is not None)
            intervals[key]=dict(undefined=undefined,interval=None if undefined else [values[int(.025*(draws-1))],values[int(.975*(draws-1))]])
        result['population_weighted' if weighted else 'equal_stratum']=dict(point=point,intervals=intervals)
    return result

if __name__=='__main__':
    import sys
    source=json.loads(Path(sys.argv[1]).read_text())
    print(json.dumps(analysis(source['rows'],source['population']),indent=2))
