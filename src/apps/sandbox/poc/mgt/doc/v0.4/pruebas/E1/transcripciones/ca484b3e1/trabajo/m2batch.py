import numpy as np, sys, time, pickle
from scipy.optimize import minimize
sys.path.insert(0,'/tmp/e1/ca484b3e1')
from sq import *
P_=len(I)
MI=np.zeros((P_,N));MI[np.arange(P_),I]=1
MJ=np.zeros((P_,N));MJ[np.arange(P_),J]=1

def beg(x,y,t,s):
    c=np.cos(t); sn=np.sin(t)
    e=0.5*(np.abs(c)+np.abs(sn))
    de=0.5*(-np.sign(c)*sn+np.sign(sn)*c)
    gx=np.zeros_like(x);gy=np.zeros_like(x);gt=np.zeros_like(x)
    E=np.zeros(x.shape[0])
    for v,sg,gv in ((x-e,1,gx),(s-x-e,-1,gx),(y-e,1,gy),(s-y-e,-1,gy)):
        q=np.minimum(0,v); E+=np.sum(q*q,1); gv+=2*q*sg; gt+=2*q*(-de)
    xi,xj=x[:,I],x[:,J]; yi,yj=y[:,I],y[:,J]; ti,tj=t[:,I],t[:,J]
    dx=xi-xj; dy=yi-yj; dl=tj-ti
    cd,sd=np.cos(dl),np.sin(dl)
    g=0.5*(np.abs(cd)+np.abs(sd)); dg=0.5*(-np.sign(cd)*sd+np.sign(sd)*cd)
    ci,si=np.cos(ti),np.sin(ti); cj,sj=np.cos(tj),np.sin(tj)
    projs=np.stack([dx*ci+dy*si, -dx*si+dy*ci, dx*cj+dy*sj, -dx*sj+dy*cj])
    dps=np.stack([-dx*si+dy*ci, -dx*ci-dy*si, -dx*sj+dy*cj, -dx*cj-dy*sj])
    axs=np.stack([ci,-si,cj,-sj]); ays=np.stack([si,ci,sj,cj])
    ovs=0.5+g-np.abs(projs)
    k=np.argmin(ovs,0)
    take=lambda A: np.take_along_axis(A,k[None],0)[0]
    ov=take(ovs); p=take(projs); dp=take(dps); ax=take(axs); ay=take(ays)
    ov=np.maximum(ov,0)
    E+=np.sum(ov*ov,1)
    w=2*ov*np.sign(p)
    fx=-w*ax; fy=-w*ay   # d/d xi
    gx+=fx@MI - fx@MJ; gy+=fy@MI - fy@MJ
    gtj=2*ov*dg - np.where(k>=2, w*dp, 0)
    gti=-2*ov*dg - np.where(k<2, w*dp, 0)
    gt+=gti@MI+gtj@MJ
    return E,gx,gy,gt

if __name__=="__main__":
    s=float(sys.argv[1]); seed=int(sys.argv[2]); B=int(sys.argv[3]); iters=int(sys.argv[4])
    rng=np.random.default_rng(seed)
    x=rng.uniform(0.5,s-0.5,(B,N)); y=rng.uniform(0.5,s-0.5,(B,N)); t=rng.uniform(0,np.pi/2,(B,N))
    pz=float(sys.argv[5]) if len(sys.argv)>5 else 0.5; msk=rng.random((B,N))<pz; t[msk]=0

    def minit(s):
        pts=[(0.5,0.5),(s-0.5,0.5),(0.5,s-0.5),(s-0.5,s-0.5)]
        kb=rng.integers(2,9); sides=rng.integers(0,4,kb)
        for sd in range(4):
            m=min(np.sum(sides==sd),2)
            if m==0: continue
            if m==1: a=[rng.uniform(1.5,s-1.5)]
            else:
                a1=rng.uniform(1.5,s-2.5); a=[a1,rng.uniform(a1+1,s-1.5)]
            for aa in a: pts.append({0:(aa,0.5),1:(s-0.5,aa),2:(aa,s-0.5),3:(0.5,aa)}[sd])
        nb=len(pts); th=rng.uniform(np.radians(10),np.radians(45)); th2=rng.uniform(np.radians(10),np.radians(45)) if rng.random()<0.4 else th
        xx=[p[0] for p in pts]; yy=[p[1] for p in pts]; tt=[0.0]*nb
        for k in range(N-nb):
            xx.append(rng.uniform(1.2,s-1.2)); yy.append(rng.uniform(1.2,s-1.2)); tt.append((th if rng.random()<0.6 else th2)+rng.normal(0,0.02))
        return xx,yy,tt
    for b in range(B):
        x[b],y[b],t[b]=minit(s)
    vx=np.zeros_like(x);vy=np.zeros_like(x);vt=np.zeros_like(x)
    lr=0.02; mom=0.9
    t0=time.time()
    for it in range(iters):
        # noise annealing
        E,gx,gy,gt=beg(x,y,t,s)
        vx=mom*vx-lr*gx; vy=mom*vy-lr*gy; vt=mom*vt-lr*gt
        x+=vx;y+=vy;t+=vt
        if it<iters*0.6 and it%50==0:
            amp=0.05*(1-it/(0.6*iters))
            x+=rng.normal(0,amp,x.shape);y+=rng.normal(0,amp,x.shape);t+=rng.normal(0,amp,x.shape)
    E=beg(x,y,t,s)[0]
    o=np.argsort(E)
    print("time",time.time()-t0,"E sorted",E[o[:10]])
    out=[]
    for b in o[:8]:
        z=np.concatenate([x[b],y[b],t[b]])
        z=minimize(eg,z,args=(s,0),jac=True,method='L-BFGS-B',options={'maxiter':5000,'ftol':1e-16,'gtol':1e-14}).x
        out.append((energy(z,s),z))
    out.sort(key=lambda a:a[0])
    print([ "%.2e"%a[0] for a in out])
    pickle.dump(out,open('/tmp/e1/ca484b3e1/m2batch_%s_%d.pkl'%(s,seed),'wb'))
