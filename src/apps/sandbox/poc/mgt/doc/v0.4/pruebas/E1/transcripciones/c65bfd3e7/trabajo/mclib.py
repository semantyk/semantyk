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
