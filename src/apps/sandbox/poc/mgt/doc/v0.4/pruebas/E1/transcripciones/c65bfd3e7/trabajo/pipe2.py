import numpy as np, sys, time
from mc2 import run
from polish import polish
from check import check, polys
seed=int(sys.argv[1]); TT=float(sys.argv[2]); R=int(sys.argv[3]); mode=sys.argv[4]
rng=np.random.default_rng(seed)
def randinit(S=8.5):
    L=[]
    while len(L)<17:
        x,y=rng.uniform(0.75,S-0.75,2); t=rng.uniform(0,np.pi/2)
        if all(np.hypot(x-a,y-b)>1.42 for a,b,_ in L): L.append((x,y,t))
    return np.array(L)
def hopinit(fn):
    A=np.loadtxt(fn); f=rng.uniform(1.03,1.1)
    A[:,:2]*=f
    k=rng.integers(2,6); idx=rng.choice(17,k,replace=False)
    A[idx,2]+=rng.normal(0,0.4,k)
    # resolve overlaps for perturbed by random repositioning if needed - rely on MC: must start feasible
    P=polys(A)
    from check import sep
    for _ in range(200):
        bad=[i for i in idx if any(sep(P[i],P[j])<0 for j in range(17) if j!=i) or np.vstack([P[i]]).min()<0]
        if not bad: break
        for i in bad:
            A[i,2]=rng.uniform(0,np.pi/2); A[i,:2]+=rng.normal(0,0.1,2)
        P=polys(A)
    # global expansion if still bad
    for _ in range(30):
        A[:,0]-=min(np.vstack(polys(A))[:,0].min(),0)-1e-9; A[:,1]-=min(np.vstack(polys(A))[:,1].min(),0)-1e-9
        P=polys(A)
        if all(sep(P[i],P[j])>=0 for i in range(17) for j in range(i+1,17)) and np.vstack(P).min()>=0: break
        A[:,:2]*=1.05
    return A
gb=9
for r in range(R):
    P1=float(rng.choice([3000,10000])); P0=float(rng.choice([100,300,1000]))
    init=randinit() if mode=='r' else hopinit(mode)
    s,B=run(seed*1000+r,TT,P0,P1,init=init)
    try:
        C,S,res=polish(B); s2,mn,w=check(C)
    except Exception as e:
        s2=9; w=-1; mn=0
    ok=w>-1e-9 and mn>-1e-9
    print(seed,r,P0,P1,round(s,5),round(s2,6),ok,flush=True)
    if ok and s2<gb: gb=s2; np.savetxt(f'pq_{seed}.txt',C,fmt='%.16f')
