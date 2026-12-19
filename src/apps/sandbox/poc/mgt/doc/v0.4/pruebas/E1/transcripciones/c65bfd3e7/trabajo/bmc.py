import numpy as np, sys, time
N=17
loc=np.array([[1,1],[-1,1],[-1,-1],[1,-1]])*0.5
I,J=np.triu_indices(N,1)
def verts(X,Y,T):
    c,s=np.cos(T),np.sin(T)
    return X[...,None]+loc[:,0]*c[...,None]-loc[:,1]*s[...,None], Y[...,None]+loc[:,0]*s[...,None]+loc[:,1]*c[...,None]
def sepaxes(ax,ay,vx1,vy1,vx2,vy2):
    p1=vx1*ax[...,None]+vy1*ay[...,None]; p2=vx2*ax[...,None]+vy2*ay[...,None]
    return (p1.max(-1)<=p2.min(-1))|(p2.max(-1)<=p1.min(-1))
def pairs_overlap(X,Y,T):
    VX,VY=verts(X,Y,T)  # B,N,4
    a1x,a1y=np.cos(T),np.sin(T)
    vx1,vy1,vx2,vy2=VX[:,I],VY[:,I],VX[:,J],VY[:,J]
    sep=np.zeros(vx1.shape[:2],bool)
    for (ax,ay) in ((a1x[:,I],a1y[:,I]),(-a1y[:,I],a1x[:,I]),(a1x[:,J],a1y[:,J]),(-a1y[:,J],a1x[:,J])):
        sep|=sepaxes(ax,ay,vx1,vy1,vx2,vy2)
    return ~sep.all(1)
def run(B,seed,TT,P0,P1,S0=8.5,init=None):
    rng=np.random.default_rng(seed)
    if init is not None: return run_init(B,rng,TT,P0,P1,init)
    # init: random grid placement with spacing
    X=np.zeros((B,N));Y=np.zeros((B,N))
    g=np.array([(i,j) for i in range(5) for j in range(5)])
    for b in range(B):
        sel=rng.choice(25,N,replace=False); X[b]=g[sel,0]*1.6+0.8+rng.uniform(-.05,.05,N); Y[b]=g[sel,1]*1.6+0.8+rng.uniform(-.05,.05,N)
    T=rng.uniform(0,np.pi/2,(B,N))
    return loop(B,rng,TT,P0,P1,X,Y,T)
def run_init(B,rng,TT,P0,P1,init):
    X=np.zeros((B,N));Y=np.zeros((B,N));T=np.zeros((B,N))
    for b in range(B):
        f=rng.uniform(1.02,1.12)
        A=init.copy(); A[:,:2]=A[:,:2]*f+0.01
        X[b],Y[b],T[b]=A[:,0],A[:,1],A[:,2]
    return loop(B,rng,TT,P0,P1,X,Y,T)
def loop(B,rng,TT,P0,P1,X,Y,T):
    VX,VY=verts(X,Y,T)
    S=np.maximum(VX.max((1,2)),VY.max((1,2)))
    step=np.full(B,0.2); vstep=np.full(B,0.01)
    acc=np.zeros(B); vacc=np.zeros(B); cnt=0; vcnt=0
    bestS=S.copy(); best=np.stack([X,Y,T],2).copy()
    t0=time.time(); it=0; ar=np.arange(B)
    while True:
        el=(time.time()-t0)/TT
        if el>1: break
        P=P0*(P1/P0)**el
        for _ in range(17):
            it+=1
            i=rng.integers(N,size=B)
            nx=X[ar,i]+rng.normal(0,1,B)*step; ny=Y[ar,i]+rng.normal(0,1,B)*step; nt=T[ar,i]+rng.normal(0,1,B)*step
            vx,vy=verts(nx,ny,nt) # B,4
            inside=(vx.min(1)>=0)&(vy.min(1)>=0)&(vx.max(1)<=S)&(vy.max(1)<=S)
            # vs others
            c,s=np.cos(nt),np.sin(nt)
            sep=sepaxes(np.repeat(c[:,None],N,1),np.repeat(s[:,None],N,1),vx[:,None,:],vy[:,None,:],VX,VY)
            sep|=sepaxes(np.repeat(-s[:,None],N,1),np.repeat(c[:,None],N,1),vx[:,None,:],vy[:,None,:],VX,VY)
            oc,os_=np.cos(T),np.sin(T)
            sep|=sepaxes(oc,os_,vx[:,None,:],vy[:,None,:],VX,VY)
            sep|=sepaxes(-os_,oc,vx[:,None,:],vy[:,None,:],VX,VY)
            sep[ar,i]=True
            ok=inside&sep.all(1)
            X[ar[ok],i[ok]]=nx[ok];Y[ar[ok],i[ok]]=ny[ok];T[ar[ok],i[ok]]=nt[ok]
            VX[ar[ok],i[ok]]=vx[ok];VY[ar[ok],i[ok]]=vy[ok]
            acc+=ok; cnt+=1
        # volume move
        f=np.exp(rng.normal(0,1,B)*vstep); nS=S*f
        nX=X*f[:,None]; nY=Y*f[:,None]; nVX,nVY=verts(nX,nY,T)
        lp=-P*(nS**2-S**2)+2*N*np.log(f)
        okv=np.log(rng.random(B))<lp
        shrink=f<1
        fits=(np.maximum(nVX.max((1,2)),nVY.max((1,2)))<=nS)&(nVX.min((1,2))>=0)&(nVY.min((1,2))>=0)
        okv&=fits
        if (okv&shrink).any():
            ov=pairs_overlap(nX,nY,T)
            okv&=~(ov&shrink)
        X[okv]=nX[okv];Y[okv]=nY[okv];VX[okv]=nVX[okv];VY[okv]=nVY[okv];S[okv]=nS[okv]
        vacc+=okv; vcnt+=1
        Sa=np.maximum(VX.max((1,2)),VY.max((1,2)))
        imp=Sa<bestS-1e-12
        bestS[imp]=Sa[imp]; best[imp]=np.stack([X[imp],Y[imp],T[imp]],2)
        if cnt>=500:
            r=acc/cnt; step=np.where(r<0.3,step*0.8,np.where(r>0.5,step*1.25,step)); step=np.minimum(step,0.5); acc[:]=0; cnt=0
            vr=vacc/vcnt; vstep=np.where(vr<0.3,vstep*0.8,np.where(vr>0.5,vstep*1.25,vstep)); vstep=np.minimum(vstep,0.02); vacc[:]=0; vcnt=0
    print("moves per chain",it)
    return bestS,best
if __name__=='__main__':
    B=int(sys.argv[1]); seed=int(sys.argv[2]); TT=float(sys.argv[3]); P0=float(sys.argv[4]); P1=float(sys.argv[5])
    t=time.time()
    init=np.loadtxt(sys.argv[6]) if len(sys.argv)>6 else None
    bS,b=run(B,seed,TT,P0,P1,init=init)
    np.save(f'bmc_{seed}.npy',b); np.save(f'bmcS_{seed}.npy',bS)
    print(np.sort(bS)[:10], time.time()-t)
