import pandas as pd, numpy as np, sys
from difflib import SequenceMatcher
from scipy.optimize import linear_sum_assignment
A=pd.read_pickle('work/A.pkl');B=pd.read_pickle('work/B.pkl')
def sim(a,b):
    if not a or not b: return None
    if a==b: return 1.0
    return SequenceMatcher(None,a,b).ratio()
def namesim(a,b):
    if not a or not b: return 0.0
    if a==b: return 1.0
    ta,tb=a.split(),b.split()
    # initials / compound partial
    best=SequenceMatcher(None,a,b).ratio()
    if len(tb)==1 and len(tb[0])==1 and ta[0][0]==tb[0]: best=max(best,0.8)
    if len(ta)==1 and len(ta[0])==1 and tb[0][0]==ta[0]: best=max(best,0.8)
    if ta[0]==tb[0]: best=max(best,0.85)
    # compound with initial e.g. "cema s"
    if len(ta)==len(tb) and all(x==y or (len(y)==1 and x[0]==y) or (len(x)==1 and y[0]==x) for x,y in zip(ta,tb)): best=max(best,0.85)
    if set(ta)&set(tb): best=max(best,0.8)
    return best
def datesim(a,b):
    if a==b: return 1.0
    ya,ma,da=a.split('-'); yb,mb,db=b.split('-')
    diff=sum(x!=y for x,y in zip(a,b))
    if ya==yb and ma==db and da==mb: return 0.6
    if diff==1: return 0.7
    if (ya,ma)==(yb,mb) or (ya,da)==(yb,db): return 0.45
    if ma==mb and da==db and abs(int(ya)-int(yb))<=10: return 0.5
    if diff==2: return 0.3
    return 0.0
Ar=A.to_dict('records'); Br=B.to_dict('records')
# blocking
from collections import defaultdict
idx=defaultdict(set)
def keys(pats,date,nom):
    k=set()
    for p in pats:
        if p: k.add(('p',p[:2])); k.add(('p3',p[-3:]))
    k.add(('d',date)); 
    if nom: k.add(('n',nom.split()[0][:3]))
    return k
for j,b in enumerate(Br):
    toks=(b['pat']+' '+b['mat']).split()
    for k in keys(toks,b['fecha'],None): idx[k].add(j)
rows=[]
for i,a in enumerate(Ar):
    cand=set()
    for k in keys([a['pat'],a['mat']],a['fecha'],None): cand|=idx.get(k,set())
    for j in cand:
        b=Br[j]
        toks=(b['pat']+' '+b['mat']).split()
        orders=[]
        if len(toks)>=2:
            p1,m1=toks[0],' '.join(toks[1:]); p2,m2=toks[-1],' '.join(toks[:-1])
            pref = 1 if b['lote']=='L3' else 0
            orders=[(p1,m1,0.0 if pref==0 else 0.03),(p2,m2,0.0 if pref==1 else 0.03)]
        elif toks: orders=[(toks[0],'',0.0)]
        else: orders=[('','',0)]
        best=-9
        for p,m,pen in orders:
            sp=sim(a['pat'],p) or 0
            sm=sim(a['mat'],m)
            sapell = 2.0*sp + (1.2*sm if sm is not None else 0.6*1.0 if not m else 0)
            # missing materno: neutral-ish
            if sm is None: sapell = 2.0*sp + 0.75
            s=sapell-pen
            best=max(best,s)
        sn=namesim(a['nom'],b['nom'])
        sd=datesim(a['fecha'],b['fecha'])
        smu=1.0 if a['mun']==b['mun'] else (SequenceMatcher(None,a['mun'],b['mun']).ratio()>0.85)*0.8
        score=best+2.0*sn+2.5*sd+0.7*smu
        if best>1.4 and score>4.5:
            rows.append((i,j,score,best,sn,sd,smu))
R=pd.DataFrame(rows,columns=['i','j','score','sap','sn','sd','smu'])
R.to_pickle('work/R.pkl')
print(len(R))
