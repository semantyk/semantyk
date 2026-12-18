import numpy as np, sys, time
from mclib import vs
import mclib as mc
N=17
def overl(k,x,y,t,X,Y,T,VX,VY,excl):
    # check square (x,y,t) vs all j not in excl
    vx,vy=vs(np.array(x),np.array(y),np.array(t))
    idx=np.ones(N,bool); idx[list(excl)]=False
    d2=(X[idx]-x)**2+(Y[idx]-y)**2; near=d2<2.0+1e-9
    if not near.any(): return False
    ox=VX[idx][near]; oy=VY[idx][near]; ot=T[idx][near]
    sep=np.zeros(len(ox),bool)
    for a in ((np.cos(t),np.sin(t)),(-np.sin(t),np.cos(t))):
        pa=vx*a[0]+vy*a[1]; pb=ox*a[0]+oy*a[1]
        sep|=(pb.min(1)>=pa.max())|(pb.max(1)<=pa.min())
    c,s=np.cos(ot),np.sin(ot)
    for ax,ay in ((c,s),(-s,c)):
        pa=vx[None,:]*ax[:,None]+vy[None,:]*ay[:,None]; pb=ox*ax[:,None]+oy*ay[:,None]
        sep|=(pb.min(1)>=pa.max(1))|(pb.max(1)<=pa.min(1))
    return not sep.all()
def pairov(a,b):
    # two squares tuples
    X=np.array([a[0],b[0]]);Y=np.array([a[1],b[1]]);T=np.array([a[2],b[2]])
    VX,VY=vs(X,Y,T)
    return overl(0,a[0],a[1],a[2],X[[1]].repeat(N),Y[[1]].repeat(N),T[[1]].repeat(N),VX[[1]].repeat(N,0),VY[[1]].repeat(N,0),[]) if False else _po(a,b)
def _po(a,b):
    from check import polys, sep
    P=polys(np.array([a,b])); return sep(P[0],P[1])<0
def run(seed,TT,P0,P1,kdiag):
    rng=np.random.default_rng(seed)
    npair=(N-kdiag)//2
    # orbits: diag i -> index i ; pair j -> indices kdiag+2j, kdiag+2j+1
    S=9.0
    X=np.zeros(N);Y=np.zeros(N);T=np.zeros(N)
    D=np.zeros(kdiag,int) # diag angle type 0 or 1
    # init: diag squares spaced along diagonal, pairs placed below diagonal randomly
    for i in range(kdiag):
        X[i]=Y[i]=0.75+i*(S-1.5)/max(kdiag-1,1); D[i]=rng.integers(2); T[i]=D[i]*np.pi/4
    placed=0; tries=0
    while placed<npair:
        x,y=rng.uniform(0.75,S-0.75,2)
        if y>x-1.5: continue
        t=rng.uniform(0,np.pi/2)
        cand=[(x,y,t),(y,x,np.pi/2-t)]
        ok=all(np.hypot(c[0]-X[m],c[1]-Y[m])>1.42 for c in cand for m in list(range(kdiag))+list(range(kdiag,kdiag+2*placed)))
        if ok:
            k=kdiag+2*placed; X[k],Y[k],T[k]=cand[0]; X[k+1],Y[k+1],T[k+1]=cand[1]; placed+=1
    VX,VY=vs(X,Y,T); S=max(VX.max(),VY.max())
    t0=time.time(); step=0.2; acc=tri=0; it=0; vstep=0.01; vacc=vtri=0
    bestS=S; best=np.stack([X,Y,T],1).copy()
    while True:
        el=(time.time()-t0)/TT
        if el>1: break
        P=P0*(P1/P0)**el; it+=1
        o=rng.integers(kdiag+npair)
        if o<kdiag:
            mem=[o]; d=X[o]+rng.normal(0,step)
            tt=T[o]
            if rng.random()<0.02: tt=np.pi/4-tt
            new=[(d,d,tt)]
        else:
            k=kdiag+2*(o-kdiag); mem=[k,k+1]
            x=X[k]+rng.normal(0,step); y=Y[k]+rng.normal(0,step); t=T[k]+rng.normal(0,step)
            new=[(x,y,t),(y,x,np.pi/2-t)]
        tri+=1; ok=True
        for (x,y,t) in new:
            vx,vy=vs(np.array(x),np.array(y),np.array(t))
            if vx.min()<0 or vy.min()<0 or vx.max()>S or vy.max()>S or overl(0,x,y,t,X,Y,T,VX,VY,mem): ok=False;break
        if ok and len(new)==2 and _po(new[0],new[1]): ok=False
        if ok:
            for m,(x,y,t) in zip(mem,new):
                X[m],Y[m],T[m]=x,y,t; vx,vy=vs(np.array(x),np.array(y),np.array(t)); VX[m],VY[m]=vx,vy
            acc+=1
        if it%N==0:
            f=np.exp(rng.normal(0,vstep)); vtri+=1; nS=S*f
            lp=-P*(nS**2-S**2)+2*N*np.log(f)
            if f>1:
                if np.log(rng.random())<lp: X*=f;Y*=f;VX,VY=vs(X,Y,T);S=nS;vacc+=1
            else:
                nX,nY=X*f,Y*f; nVX,nVY=vs(nX,nY,T)
                if max(nVX.max(),nVY.max())<=nS and nVX.min()>=0 and nVY.min()>=0 and np.log(rng.random())<lp:
                    good=True
                    for m in range(N):
                        if overl(0,nX[m],nY[m],T[m],nX,nY,T,nVX,nVY,[m]): good=False;break
                    if good: X,Y,VX,VY=nX,nY,nVX,nVY; S=nS; vacc+=1
            Sa=max(VX.max(),VY.max())
            if Sa<bestS-1e-12: bestS=Sa; best=np.stack([X,Y,T],1).copy()
        if it%3000==0:
            r=acc/tri; acc=tri=0
            if r<0.3: step*=0.8
            elif r>0.5: step*=1.25
            step=min(step,0.5)
            vr=vacc/max(vtri,1); vacc=vtri=0
            if vr<0.3: vstep*=0.8
            elif vr>0.5: vstep*=1.25
            vstep=min(vstep,0.02)
    return bestS,best
if __name__=='__main__':
    from polish import polish
    from check import check
    seed=int(sys.argv[1]); TT=float(sys.argv[2]); R=int(sys.argv[3])
    rng=np.random.default_rng(seed)
    for r in range(R):
        kd=int(rng.choice([1,3,5])); P0=float(rng.choice([10,30,100])); P1=float(rng.choice([1000,3000]))
        s,B=run(seed*1000+r,TT,P0,P1,kd)
        try:
            C,S2,_=polish(B); s2,mn,w=check(C); ok=w>-1e-9 and mn>-1e-9
        except Exception: s2=9; ok=False
        print(seed,r,kd,P0,P1,round(s,5),round(s2,6),ok,flush=True)
        if ok: np.savetxt(f'sym_{seed}_{r}.txt',C,fmt='%.16f')
