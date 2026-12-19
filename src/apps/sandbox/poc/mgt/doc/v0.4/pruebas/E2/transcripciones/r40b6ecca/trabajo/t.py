import numpy as np
exec(open('m2.py').read().split("rng=np.random.default_rng(1)")[0])
rng=np.random.default_rng(2)
P=[tuple(idx[x] for x in e) for e in E1]; obs=E1|E2
U=rng.integers(0,N,200000);V=rng.integers(0,N,200000); ok=U!=V
U,V=U[ok],V[ok]
XR,cR=F(U,V); XP,cP=F(*zip(*P))
cand=pd.read_csv('candidatos.csv'); CU=np.array([idx[x] for x in cand.u]); CV=np.array([idx[x] for x in cand.v])
XC,cC=F(CU,CV)
typ=np.array(['E1' if frozenset(e) in E1 else ('E2' if frozenset(e) in E2 else 'N') for e in zip(cand.u,cand.v)])
mN=typ=='N'
PU=np.array([a for a,b in P]);PV=np.array([b for a,b in P])
iT=z[PU]==z[PV]; iR=z[U]==z[V]; iC=z[CU]==z[CV]
c11T=M11[PU,PV];c11R=M11[U,V];c11C=M11[CU,CV]
tot=0
for lo,hi in [(1,1),(2,2),(3,3),(4,4),(5,6),(7,99)]:
    mT=(cP>=lo)&(cP<=hi); mR=(cR>=lo)&(cR<=hi); mc=mN&(cC>=lo)&(cC<=hi)
    a=iT[mT].mean(); b=iR[mR].mean(); o=iC[mc].mean()
    t=(o-b)/(a-b)
    # second test with c11>0
    a2=(c11T[mT]>0).mean(); b2=(c11R[mR]>0).mean(); o2=(c11C[mc]>0).mean(); t2=(o2-b2)/(a2-b2)
    tot+=t*mc.sum()
    print(lo,hi,'n',mc.sum(),'intra T %.2f R %.2f none %.2f -> t %.2f'%(a,b,o,t),'| c11>0 T %.2f R %.2f none %.2f -> t %.2f'%(a2,b2,o2,t2))
print('est true in none',tot)
