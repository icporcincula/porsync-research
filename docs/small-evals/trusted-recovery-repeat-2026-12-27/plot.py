"""Standalone chart from released anonymous numeric evidence only."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE=Path(__file__).resolve().parent
report=json.loads((HERE/'analysis.json').read_text('utf8'))
rows=[json.loads(line) for line in (HERE/'results.jsonl').read_text('utf8').splitlines()]
modes=('stock','gate','recovery')
labels=('Stock v5','Trusted gate','Gate + recovery')
passes=[report['counts'][mode]['correct_return'] for mode in modes]
fails=[report['counts'][mode]['false_completion'] for mode in modes]
other=[50-a-b for a,b in zip(passes,fails)]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,(ax,ci)=plt.subplots(1,2,figsize=(13,6),gridspec_kw={'width_ratios':[1,1.4]})
colors=('#246b58','#c56836','#d6d9df')
ax.bar(labels,passes,color=colors[0],label='Done; passes tests')
ax.bar(labels,fails,bottom=passes,color=colors[1],label='Done; fails tests')
ax.bar(labels,other,bottom=[a+b for a,b in zip(passes,fails)],color=colors[2],label='Not returned done')
for i,(a,b,c) in enumerate(zip(passes,fails,other)):
    if a:ax.text(i,a/2,str(a),ha='center',va='center',color='white',weight='bold')
    if b:ax.text(i,a+b/2,str(b),ha='center',va='center',color='white',weight='bold')
    if c:ax.text(i,a+b+c/2,str(c),ha='center',va='center',color='#303640',weight='bold')
ax.set_ylim(0,52);ax.set_ylabel('Attempts (50 per mode)')
ax.set_title('Returned patch conformance',loc='left',weight='bold',pad=14)
ax.legend(frameon=False,loc='upper left',bbox_to_anchor=(-0.02,-0.07),fontsize=8.5,ncol=3,columnspacing=1,handlelength=1.2)
ci.axvline(0,color='#9097a2',lw=1)
names=[];bounds=[]
for pair in ('gate-stock','recovery-gate','recovery-stock'):
    for metric,label,color in (('correct_return','pass return',colors[0]),('false_completion','fail return',colors[1])):
        value=report[pair+':'+metric];y=len(names)
        x=100*value['difference'];low,high=[100*v for v in value['ci95']]
        ci.errorbar(x,y,xerr=[[x-low],[high-x]],fmt='o',color=color,capsize=4,ms=6)
        names.append(pair.replace('-', ' − ')+': '+label);bounds.extend((low,high))
ci.set_yticks(range(len(names)),names,fontsize=9);ci.invert_yaxis()
ci.set_xlabel('Difference per case (percentage points)')
ci.set_xlim(min(bounds+[0])-5,max(bounds+[0])+5)
ci.set_title('Paired differences and 95% intervals',loc='left',weight='bold',pad=14)
ci.grid(axis='x',alpha=.18)
fig.suptitle('Trusted recovery repeat: withheld upstream-test conformance',x=.06,ha='left',weight='bold',fontsize=15)
fig.text(.06,.035,'50 previously used cases · One repeat · Known grade mismatches · Incomplete independent review\n'
         'These are test-conformance results; no issue-level correctness or default-change claim.',fontsize=9,color='#4c5563')
fig.subplots_adjust(left=.06,right=.98,top=.84,bottom=.23,wspace=.72)
fig.savefig(HERE/'conformance.png',dpi=200,facecolor='white',metadata={'Description':'Anonymous frozen-grade conformance results and repository-bootstrap intervals'})
print(HERE/'conformance.png')
