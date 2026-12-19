import numpy as np, pandas as pd
d=np.load('post2.npz'); pE2=d['pE2']; typ=d['typ']; ci=d['ci']
cand=pd.read_csv('candidatos.csv')
mE2=typ=='E2'
p=np.zeros(len(typ)); p[typ=='E1']=1.0
def cal(mask,target):
    o=pE2[mask]/(1-pE2[mask]+1e-12); lo,hi=-10,10
    for _ in range(100):
        m=(lo+hi)/2; s=(o*np.exp(m)/(1+o*np.exp(m))).sum()
        if s>target: hi=m
        else: lo=m
    return o*np.exp(m)/(1+o*np.exp(m)), m
pi,mi=cal(mE2&ci,673); pe,me=cal(mE2&~ci,130); print('shifts',mi,me)
p[mE2&ci]=pi; p[mE2&~ci]=pe
Ttot=p.sum()+5
best=None
for t in np.linspace(0.05,0.95,91):
    sel=p>t; tp=p[sel].sum(); f1=2*tp/(sel.sum()+Ttot)
    if best is None or f1>best[0]: best=(f1,t,sel.sum())
print('best expected F1',best)
for t in [0.3,0.4,0.5]:
    sel=p>t; print(t,sel.sum(),2*p[sel].sum()/(sel.sum()+Ttot), 'intraE2',(sel&mE2&ci).sum(),'interE2',(sel&mE2&~ci).sum())
# compare baseline
sel=(typ=='E1')|(mE2&ci); print('base-noN F1exp',2*p[sel].sum()/(sel.sum()+Ttot))
sel=p>best[1]
cand[sel].to_csv('resp_fin.csv',index=False); print(sel.sum())
