import numpy as np, sys, time
N=17
loc=np.array([[1,1],[-1,1],[-1,-1],[1,-1]])*0.5
def vs(x,y,t):
    c,s=np.cos(t),np.sin(t)
    vx=x[...,None]+loc[:,0]*c[...,None]-loc[:,1]*s[...,None]
    vy=y[...,None]+loc[:,0]*s[...,None]+loc[:,1]*c[...,None]
    return vx,vy
def overlap1(i,x,y,t,VX,VY,eps=0.0):
    # does square i (given new params x,y,t) overlap any other? VX,VY arrays (N,4) of others current
    vx,vy=vs(np.array(x),np.array(y),np.array(t))
    idx=np.arange(N)!=i
    d2=(X[idx]-x)**2+(Y[idx]-y)**2
    near=d2<2.0+1e-9
    if not near.any(): return False
    ox=VX[idx][near]; oy=VY[idx][near]; ot=T[idx][near]
    sep=np.zeros(len(ox),bool)
    axes=[(np.cos(t),np.sin(t)),(-np.sin(t),np.cos(t))]
    for a in axes:
        pa=vx*a[0]+vy*a[1]; pb=ox*a[0]+oy*a[1]
        sep|=(pb.min(1)>=pa.max()-eps)|(pb.max(1)<=pa.min()+eps)
    c,s=np.cos(ot),np.sin(ot)
    for ax,ay in ((c,s),(-s,c)):
        pa=vx[None,:]*ax[:,None]+vy[None,:]*ay[:,None]; pb=ox*ax[:,None]+oy*ay[:,None]
        sep|=(pb.min(1)>=pa.max(1)-eps)|(pb.max(1)<=pa.min(1)+eps)
    return not sep.all()
def anyoverlap(X,Y,T):
    VX,VY=vs(X,Y,T)
    for i in range(N):
        pass
seed=int(sys.argv[1]); T_=float(sys.argv[2]); rng=np.random.default_rng(seed)
init=sys.argv[3] if len(sys.argv)>3 else None
if init:
    A=np.loadtxt(init); X,Y,T=A[:,0].copy(),A[:,1].copy(),A[:,2].copy()
    S=max(vs(X,Y,T)[0].max(),vs(X,Y,T)[1].max())
else:
    S=7.0
    X=(np.arange(N)%5)*1.4+0.7; Y=(np.arange(N)//5)*1.4+0.7; T=rng.uniform(0,np.pi/2,N)
VX,VY=vs(X,Y,T)
t0=time.time(); step=0.2; astep=0.3; acc=0; tries=0
best=S; it=0
while time.time()-t0<T_:
    it+=1
    i=rng.integers(N)
    nx=X[i]+rng.normal(0,step); ny=Y[i]+rng.normal(0,step); nt=T[i]+rng.normal(0,astep)
    vx,vy=vs(np.array(nx),np.array(ny),np.array(nt))
    tries+=1
    if vx.min()>=0 and vy.min()>=0 and vx.max()<=S and vy.max()<=S and not overlap1(i,nx,ny,nt,VX,VY):
        X[i],Y[i],T[i]=nx,ny,nt; VX[i],VY[i]=vx,vy; acc+=1
    if it%N==0:
        # try shrink: scale towards origin
        f=1-rng.uniform(0,1)*step*0.05
        nX,nY=X*f,Y*f
        nVX,nVY=vs(nX,nY,T)
        if max(nVX.max(),nVY.max())<=S*f+1e-15 and nVX.min()>=0 and nVY.min()>=0:
            ok=True
            for k in range(N):
                X_,Y_=X.copy(),Y.copy()
            # check all pairs
            Xs,Ys=X,Y
            X,Y=nX,nY
            for k in range(N):
                if overlap1(k,X[k],Y[k],T[k],nVX,nVY): ok=False;break
            if ok: S*=f; VX,VY=nVX,nVY
            else: X,Y=Xs,Ys
        else:
            S=max(VX.max(),VY.max())
    if it%2000==0:
        r=acc/tries; acc=tries=0
        if r<0.3: step*=0.8; astep*=0.8
        elif r>0.5: step*=1.2; astep*=1.2
        step=min(step,0.5); astep=min(astep,0.5)
    if it%50000==0: print(it,S,step,flush=True)
np.savetxt(f'mc_{seed}.txt',np.stack([X,Y,T],1),fmt='%.16f')
print('END',seed,S)
