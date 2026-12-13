import json,re,glob,os
D={}
for l in open(r"C:\pgshared\swebench_verified.jsonl",encoding='utf-8'):
    r=json.loads(l); D[r['instance_id']]=r['patch']
norm=lambda s:re.sub(r'\s+','',s)
def gold(p):
    add=[];rem=[]
    for ln in p.splitlines():
        if ln.startswith('+++') or ln.startswith('---'): continue
        if ln.startswith('+'): add.append(ln[1:].strip())
        elif ln.startswith('-'): rem.append(ln[1:].strip())
    return add,rem
idre=re.compile(r'[A-Za-z_][A-Za-z0-9_]{5,}')
for arm in ['opus-5-5','gpt-6.2-astra','gpt-6.1-sol','opus-5-5-vague']:
    tot=dict(fence=0,line=0,newid=0,briefs=0,flag=0)
    for f in sorted(glob.glob(rf'C:\swb\brief-ws\out\{arm}\*.BRIEF.md')):
        iid=os.path.basename(f).split('.BRIEF')[0]
        if iid not in D: continue
        b=open(f,encoding='utf-8').read(); nb=norm(b)
        add,rem=gold(D[iid])
        # verbatim gold added lines (code-like, >=20 normalized chars, not comments/blank)
        lines=[a for a in add if len(norm(a))>=20 and not a.startswith('#') and not a.startswith('"""')]
        vl=[a for a in lines if norm(a) in nb]
        remids=set(i for r in rem for i in idre.findall(r))
        bodyids=set(idre.findall(b))
        newids=set(i for a in add for i in idre.findall(a))-remids
        # identifiers only in gold + lines & also in brief, excluding ones in context(brief mentions of removed code)
        nid=sorted(i for i in newids if i in bodyids and ('_' in i or any(c.isupper() for c in i[1:])))
        fence=b.count('```')//2
        tot['briefs']+=1; tot['fence']+=fence; tot['line']+=len(vl); tot['newid']+=len(nid)
        if vl or fence:
            tot['flag']+=1
            print(arm,iid,'fences',fence,'verbatim',len(vl),vl[:2],'newids',nid[:5])
    print('==',arm,tot)
