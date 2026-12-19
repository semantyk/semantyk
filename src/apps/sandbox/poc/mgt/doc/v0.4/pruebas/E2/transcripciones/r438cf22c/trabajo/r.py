import pandas as pd, numpy as np, sys
from scipy.optimize import linear_sum_assignment
a = pd.read_csv('registro_A.csv', dtype=str).fillna(''); b = pd.read_csv('registro_B.csv', dtype=str).fillna('')
d = pd.read_pickle('cands.pkl')
a['y']=a.fecha_nac.str[:4].astype(int); a['m']=a.fecha_nac.str[5:7].astype(int); a['d']=a.fecha_nac.str[8:10].astype(int)
p=b.nacimiento.str.split('/',expand=True).astype(int); b['y']=p[2]
b['m']=np.where(b.lote.isin(['L2','L3']),p[0],p[1]); b['d']=np.where(b.lote.isin(['L2','L3']),p[1],p[0])
Y1=a.y.values[d.i]; Y2=b.y.values[d.j]; M1=a.m.values[d.i]; M2=b.m.values[d.j]; D1=a.d.values[d.i]; D2=b.d.values[d.j]
def digoff(x,y,w):
    s,t=str(x).zfill(w),str(y).zfill(w)
    if s==t: return 0
    diff=sum(c!=e for c,e in zip(s,t))
    if diff==1: return 1
    if diff==2 and sorted(s)==sorted(t): return 1
    return 2
d['dy']=[digoff(x,y,4) for x,y in zip(Y1,Y2)]; d['dm']=[digoff(x,y,2) for x,y in zip(M1,M2)]; d['dd_']=[digoff(x,y,2) for x,y in zip(D1,D2)]
d['ny']=abs(Y1-Y2); d['nm_']=abs(M1-M2); d['nd']=abs(D1-D2)
def tier(r):
    swap = r.ds==0.7
    near3 = (r.ny<=1)+(r.nm_<=1)+(r.nd<=1)==3
    if r.e==3: return 'T1'
    if swap: return 'T2'
    if r.e==2:
        # which comp differs, small digit typo?
        off = max(r.dy,r.dm,r.dd_)
        if off==1 or near3: return 'T2'
        return 'T4'
    if near3: return 'T3'
    if r.e==1 and (r.dy+r.dm+r.dd_)<=2: return 'T4'
    return 'T5'
d['tier']=d.apply(tier,axis=1)
two = d.nt>=2
d['surS'] = (d.sp>=0.8)&((~two)|(d.sm>=0.75))
d['surV'] = (d.sp>=0.85)&two&(d.sm>=0.85)
d['acc']=False
ss = d.sp + d.sm
d['surS'] = ((~two)&(d.sp>=0.8)) | (two&(d.sp>=0.6)&(d.sm>=0.5)&(ss>=1.5))
d['surV2'] = two&(d.sp>=0.75)&(d.sm>=0.75)&(ss>=1.6)
d.loc[(d.tier=='T1')&d.surS&(d.ns>=0.7),'acc']=True
d.loc[(d.tier=='T2')&(d.surV2|((~two)&(d.sp>=0.9)))&(d.ns>=0.7),'acc']=True
d.loc[(d.tier=='T3')&two&(ss>=1.7)&(d.ns>=0.75)&(d.ms>=0.8),'acc']=True
d.loc[(d.tier=='T3')&two&(ss>=1.95)&(d.ns>=0.84),'acc']=True
d.loc[(d.tier=='T4')&d.surV&(d.ns>=0.85)&(d.ms>=0.8),'acc']=True
tw={'T1':4,'T2':3,'T3':2,'T4':1.5,'T5':0}
d['w']=d.tier.map(tw)+d.sp+d.sm+d.ns+0.3*d.ms
c=d[d.acc]
ii=sorted(set(c.i)); jj=sorted(set(c.j)); ix={v:k for k,v in enumerate(ii)}; jx={v:k for k,v in enumerate(jj)}
M=np.full((len(ii),len(jj)),-1000.0)
for r in c.itertuples(): M[ix[r.i],jx[r.j]]=r.w
R,C=linear_sum_assignment(-M)
sel=pd.DataFrame([(ii[x],jj[y]) for x,y in zip(R,C) if M[x,y]>-1000],columns=['i','j']).merge(c,on=['i','j'])
print('accepted cands',len(c),'selected',len(sel)); print(sel.tier.value_counts().sort_index())
print('conflicts: i with >1 acc', (c.groupby('i').size()>1).sum(), 'j', (c.groupby('j').size()>1).sum())
if len(sys.argv)>1 and sys.argv[1]:
    pd.DataFrame({'id_a':a.id_a.values[sel.i],'id_b':b.id_b.values[sel.j]}).to_csv(sys.argv[1],index=False)
d.to_pickle('d2.pkl'); sel.to_pickle('sel.pkl')
