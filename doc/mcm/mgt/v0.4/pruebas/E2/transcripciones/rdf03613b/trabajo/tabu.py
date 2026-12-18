import numpy as np, pandas as pd, json, sys, time
d=pd.read_csv('/tmp/e2/rdf03613b/aristas.csv')
n=600
adj=[[] for _ in range(n)]
for u,v,w in d.itertuples(index=False):
    adj[u].append((v,w)); adj[v].append((u,w))
def value(x):
    return int(sum(w for u,v,w in d.itertuples(index=False) if x[u]!=x[v]))
def greedy():
    x=[-1]*n
    for i in range(n):
        s0=sum(w for j,w in adj[i] if x[j]==1)  # placing i at 0 cuts edges to side 1
        s1=sum(w for j,w in adj[i] if x[j]==0)
        x[i]=0 if s0>=s1 else 1
    return x
def gains(x):
    g=np.zeros(n)
    for i in range(n):
        s=0
        for j,w in adj[i]:
            s+= w if x[i]==x[j] else -w
        g[i]=s
    return g
def tabu(x,iters,rng,tenure=(10,30)):
    x=np.array(x); g=gains(x); cur=value(x); best=cur; bx=x.copy()
    tabu_until=np.zeros(n,dtype=np.int64)
    for it in range(iters):
        allowed=(tabu_until<=it)|(cur+g>best)
        gm=np.where(allowed,g,-1e18)
        m=gm.max()
        cand=np.flatnonzero(gm==m)
        i=int(cand[rng.integers(len(cand))])
        cur+=g[i]; xi=x[i]; x[i]=1-xi; g[i]=-g[i]
        for j,w in adj[i]:
            # before flip: same side if x[j]==xi
            if x[j]==xi: g[j]-=2*w   # was same, now different
            else: g[j]+=2*w
        tabu_until[i]=it+rng.integers(tenure[0],tenure[1])
        if cur>best: best=cur; bx=x.copy()
    return best,bx
if __name__=='__main__':
    seed=int(sys.argv[1]); T=float(sys.argv[2])
    rng=np.random.default_rng(seed)
    gx=greedy(); print('greedy',value(gx),flush=True)
    B=-1e18;BX=None;t0=time.time()
    x=gx
    while time.time()-t0<T:
        b,bx=tabu(x,20000,rng)
        if b>B: B=b;BX=bx.copy(); print('best',B,round(time.time()-t0),flush=True)
        # perturb best
        x=BX.copy(); idx=rng.choice(n,rng.integers(20,80),replace=False); x[idx]=1-x[idx]
    assert value(BX)==B
    json.dump({'lado':[int(v) for v in BX]},open(f'/tmp/e2/rdf03613b/sol_{seed}.json','w'))
    print('final',B)
