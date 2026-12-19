import numpy as np, sys, time
from mclib import vs, N
import mclib as mc
def run(seed,TT,P0,P1,init=None):
    rng=np.random.default_rng(seed)
    if init is not None:
        X,Y,T=init[:,0].copy(),init[:,1].copy(),init[:,2].copy()
    else:
        X=(np.arange(N)%5)*1.45+0.75; Y=(np.arange(N)//5)*1.45+0.75; T=rng.uniform(0,np.pi/2,N)
    VX,VY=vs(X,Y,T); S=max(VX.max(),VY.max())
    def ov(k,x,y,t):
        mc.X,mc.Y,mc.T=X,Y,T
        return mc.overlap1(k,x,y,t,VX,VY)
    t0=time.time(); step=0.2; astep=0.3; acc=tries=0; it=0
    bestS=S; best=np.stack([X,Y,T],1).copy()
    vstep=0.01; vacc=vtries=0
    while True:
        el=(time.time()-t0)/TT
        if el>1: break
        P=P0*(P1/P0)**el
        it+=1
        i=rng.integers(N)
        nx=X[i]+rng.normal(0,step); ny=Y[i]+rng.normal(0,step); nt=T[i]+rng.normal(0,astep)
        vx,vy=vs(np.array(nx),np.array(ny),np.array(nt)); tries+=1
        if vx.min()>=0 and vy.min()>=0 and vx.max()<=S and vy.max()<=S and not ov(i,nx,ny,nt):
            X[i],Y[i],T[i]=nx,ny,nt; VX[i],VY[i]=vx,vy; acc+=1
        if it%N==0:
            f=np.exp(rng.normal(0,vstep)); vtries+=1
            nS=S*f
            if f>1:
                lp=-P*(nS**2-S**2)+2*N*np.log(f)
                if np.log(rng.random())<lp:
                    X*=f;Y*=f; VX,VY=vs(X,Y,T); S=nS; vacc+=1
            else:
                nX,nY=X*f,Y*f; nVX,nVY=vs(nX,nY,T)
                if max(nVX.max(),nVY.max())<=nS and nVX.min()>=0 and nVY.min()>=0:
                    oX,oY,oVX,oVY=X,Y,VX,VY
                    X,Y,VX,VY=nX,nY,nVX,nVY; ok=True
                    for k in range(N):
                        if ov(k,X[k],Y[k],T[k]): ok=False;break
                    if ok:
                        lp=-P*(nS**2-S**2)+2*N*np.log(f)
                        if np.log(rng.random())<lp: S=nS; vacc+=1
                        else: ok=False
                    if not ok: X,Y,VX,VY=oX,oY,oVX,oVY
            # tighten S to actual
            Sa=max(VX.max(),VY.max())
            if Sa<bestS-1e-12:
                bestS=Sa; best=np.stack([X,Y,T],1).copy()
        if it%3000==0:
            r=acc/tries; acc=tries=0
            if r<0.3: step*=0.8; astep*=0.8
            elif r>0.5: step*=1.25; astep*=1.25
            step=min(step,0.5); astep=min(astep,0.5)
            vr=vacc/max(vtries,1); vacc=vtries=0
            if vr<0.3: vstep*=0.8
            elif vr>0.5: vstep*=1.25
            vstep=min(vstep,0.02)
    return bestS,best
if __name__=='__main__':
    seed=int(sys.argv[1]); TT=float(sys.argv[2]); P0=float(sys.argv[3]); P1=float(sys.argv[4]); R=int(sys.argv[5])
    gb=9
    for r in range(R):
        s,B=run(seed*100+r,TT,P0,P1)
        print(seed,r,s,flush=True)
        if s<gb: gb=s; np.savetxt(f'm2_{seed}.txt',B,fmt='%.16f')
    print('BEST',gb)
