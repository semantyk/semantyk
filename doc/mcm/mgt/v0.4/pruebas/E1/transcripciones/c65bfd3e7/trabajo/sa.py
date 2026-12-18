import numpy as np, sys, time
N=17
loc=np.array([[1,1],[-1,1],[-1,-1],[1,-1]])*0.5
def vs(x,y,t):
    c,s=np.cos(t),np.sin(t)
    return x[...,None]+loc[:,0]*c[...,None]-loc[:,1]*s[...,None], y[...,None]+loc[:,0]*s[...,None]+loc[:,1]*c[...,None]
def pen_one(vx,vy,t,ox,oy,ot):
    # penetration depth of square (vx,vy: (4,)) vs others (M,4)
    M=len(ox); pen=np.full(M,np.inf)
    c,s=np.cos(t),np.sin(t)
    for a0,a1 in ((c,s),(-s,c)):
        pa=vx*a0+vy*a1; pb=ox*a0+oy*a1
        pen=np.minimum(pen,np.minimum(pa.max(),pb.max(1))-np.maximum(pa.min(),pb.min(1)))
    c,s=np.cos(ot),np.sin(ot)
    for ax,ay in ((c,s),(-s,c)):
        pa=vx[None,:]*ax[:,None]+vy[None,:]*ay[:,None]; pb=ox*ax[:,None]+oy*ay[:,None]
        pen=np.minimum(pen,np.minimum(pa.max(1),pb.max(1))-np.maximum(pa.min(1),pb.min(1)))
    return np.maximum(pen,0)
def wall(vx,vy,S):
    return np.sum(np.maximum(-vx,0)+np.maximum(vx-S,0)+np.maximum(-vy,0)+np.maximum(vy-S,0))
def sa(S,seed,TT,T0=0.3,T1=1e-4,init=None):
    rng=np.random.default_rng(seed)
    if init is None:
        X=rng.uniform(0.5,S-0.5,N); Y=rng.uniform(0.5,S-0.5,N); T=rng.uniform(0,np.pi/2,N)
    else: X,Y,T=init[:,0].copy(),init[:,1].copy(),init[:,2].copy()
    VX,VY=vs(X,Y,T)
    PM=np.zeros((N,N))
    for i in range(N):
        idx=np.arange(N)!=i
        PM[i,idx]=pen_one(VX[i],VY[i],T[i],VX[idx],VY[idx],T[idx])
    W=np.array([wall(VX[i],VY[i],S) for i in range(N)])
    E=(PM.sum()/2+W.sum())
    t0=time.time(); step=0.3; acc=tries=0; it=0
    bestE=E; best=None
    while True:
        el=(time.time()-t0)/TT
        if el>1 or E<1e-12: break
        temp=T0*(T1/T0)**el
        it+=1
        i=rng.integers(N)
        if rng.random()<0.02:
            nx,ny,nt=rng.uniform(0.5,S-0.5),rng.uniform(0.5,S-0.5),rng.uniform(0,np.pi/2)
        else:
            nx=X[i]+rng.normal(0,step); ny=Y[i]+rng.normal(0,step); nt=T[i]+rng.normal(0,step)
        vx,vy=vs(np.array(nx),np.array(ny),np.array(nt))
        idx=np.arange(N)!=i
        pr=pen_one(vx,vy,nt,VX[idx],VY[idx],T[idx]); wn=wall(vx,vy,S)
        dE=pr.sum()-PM[i,idx].sum()+wn-W[i]
        tries+=1
        if dE<0 or rng.random()<np.exp(-dE/temp):
            X[i],Y[i],T[i]=nx,ny,nt; VX[i],VY[i]=vx,vy; PM[i,idx]=pr; PM[idx,i]=pr; W[i]=wn; E+=dE; acc+=1
            if E<bestE: bestE=E; best=np.stack([X,Y,T],1).copy()
        if it%2000==0:
            r=acc/tries; acc=tries=0
            if r<0.2: step*=0.8
            elif r>0.4: step*=1.2
            step=min(max(step,1e-4),0.5)
    if best is None: best=np.stack([X,Y,T],1).copy()
    return bestE,best
if __name__=='__main__':
    S=float(sys.argv[1]); seed=int(sys.argv[2]); TT=float(sys.argv[3]); R=int(sys.argv[4])
    from opt2 import solve
    from polish import polish
    from check import check
    for r in range(R):
        e,B=sa(S,seed*100+r,TT)
        p,e2=solve(B.reshape(-1),S)
        line=f'{seed} {r} saE={e:.3g} gradE={e2:.3g}'
        if e2<1e-14:
            try:
                C,S2,_=polish(p.reshape(-1,3)); s2,mn,w=check(C)
                line+=f' polished {s2:.6f} {w:.2g} {mn:.2g}'
                if w>-1e-9 and mn>-1e-9: np.savetxt(f'sa_{seed}_{r}.txt',C,fmt='%.16f')
            except Exception as ex: line+=' polfail'
        print(line,flush=True)
