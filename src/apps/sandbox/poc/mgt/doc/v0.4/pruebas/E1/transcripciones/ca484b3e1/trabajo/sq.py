import numpy as np, sys
from scipy.optimize import minimize
N=17
I,J=np.triu_indices(N,1)

def unpack(z):
    return z[:N],z[N:2*N],z[2*N:]

def energy(z,s,m=0.0):
    x,y,t=unpack(z)
    c=np.cos(t); sn=np.sin(t)
    # containment
    e=0.5*(np.abs(c)+np.abs(sn))+m/2
    E=np.sum(np.minimum(0,x-e)**2+np.minimum(0,s-x-e)**2+np.minimum(0,y-e)**2+np.minimum(0,s-y-e)**2)
    # pairs: axes from i and j
    dx=x[I]-x[J]; dy=y[I]-y[J]
    best=np.full(len(I),np.inf)
    for (ax,ay) in [(c[I],sn[I]),(-sn[I],c[I]),(c[J],sn[J]),(-sn[J],c[J])]:
        hi=0.5*(np.abs(c[I]*ax+sn[I]*ay)+np.abs(-sn[I]*ax+c[I]*ay))
        hj=0.5*(np.abs(c[J]*ax+sn[J]*ay)+np.abs(-sn[J]*ax+c[J]*ay))
        ov=hi+hj+m-np.abs(dx*ax+dy*ay)
        best=np.minimum(best,ov)
    E+=np.sum(np.maximum(0,best)**2)
    return E

def corners(z):
    x,y,t=unpack(z)
    out=[]
    for k in range(N):
        c=np.cos(t[k]);s=np.sin(t[k])
        u=np.array([c,s])*0.5; v=np.array([-s,c])*0.5
        p=np.array([x[k],y[k]])
        out.append(np.array([p+u+v,p-u+v,p-u-v,p+u-v]))
    return out

def check(z):
    P=corners(z)
    allp=np.vstack(P)
    # shift so min=0
    mn=allp.min(0)
    s=max(allp[:,0].max()-mn[0],allp[:,1].max()-mn[1])
    # overlap via SAT exact
    worst=-1
    x,y,t=unpack(z)
    for a in range(N):
        for b in range(a+1,N):
            best=np.inf
            for th in (t[a],t[b]):
                for ax in (np.array([np.cos(th),np.sin(th)]),np.array([-np.sin(th),np.cos(th)])):
                    pa=P[a]@ax; pb=P[b]@ax
                    ov=min(pa.max(),pb.max())-max(pa.min(),pb.min())
                    best=min(best,ov)
            worst=max(worst,best)
    return s,worst,mn

def write(z,fn):
    x,y,t=unpack(z)
    s,w,mn=check(z)
    with open(fn,'w') as f:
        for k in range(N):
            f.write("%.15f %.15f %.15f\n"%(x[k]-mn[0],y[k]-mn[1],t[k]))
    return s,w

def eg(z,s,m=0.0):
    x,y,t=unpack(z)
    gx=np.zeros(N);gy=np.zeros(N);gt=np.zeros(N)
    c=np.cos(t); sn=np.sin(t)
    e=0.5*(np.abs(c)+np.abs(sn))+m/2
    de=0.5*(-np.sign(c)*sn+np.sign(sn)*c)
    E=0.0
    for v,sg,gv in ((x-e,1,gx),(s-x-e,-1,gx),(y-e,1,gy),(s-y-e,-1,gy)):
        q=np.minimum(0,v)
        E+=np.sum(q*q)
        gv+=2*q*sg
        gt+=2*q*(-de)
    dx=x[I]-x[J]; dy=y[I]-y[J]
    ti=t[I]; tj=t[J]
    dl=tj-ti
    g=0.5*(np.abs(np.cos(dl))+np.abs(np.sin(dl)))
    dg=0.5*(-np.sign(np.cos(dl))*np.sin(dl)+np.sign(np.sin(dl))*np.cos(dl))
    cands=[]
    # axes of i
    ci,si=np.cos(ti),np.sin(ti); cj,sj=np.cos(tj),np.sin(tj)
    # (proj, dproj/dtheta_owner, ax, ay, owner) ; overlap = 0.5+g+m-|proj|
    P=[(dx*ci+dy*si, -dx*si+dy*ci, ci, si, 0),
       (-dx*si+dy*ci, -dx*ci-dy*si, -si, ci, 0),
       (dx*cj+dy*sj, -dx*sj+dy*cj, cj, sj, 1),
       (-dx*sj+dy*cj, -dx*cj-dy*sj, -sj, cj, 1)]
    ovs=np.array([0.5+g+m-np.abs(p[0]) for p in P])
    k=np.argmin(ovs,axis=0)
    ov=ovs[k,np.arange(len(I))]
    act=ov>0
    E+=np.sum(ov[act]**2)
    for kk in range(4):
        msk=act&(k==kk)
        if not msk.any(): continue
        p,dp,ax,ay,own=P[kk]
        w=2*ov[msk]; sgn=np.sign(p[msk])
        ii=I[msk]; jj=J[msk]
        # d ov / d dx = -sgn*ax
        np.add.at(gx,ii,-w*sgn*ax[msk]); np.add.at(gx,jj,w*sgn*ax[msk])
        np.add.at(gy,ii,-w*sgn*ay[msk]); np.add.at(gy,jj,w*sgn*ay[msk])
        # g term: d/dtj = dg, d/dti=-dg
        np.add.at(gt,jj,w*dg[msk]); np.add.at(gt,ii,-w*dg[msk])
        own_idx= ii if own==0 else jj
        np.add.at(gt,own_idx,-w*sgn*dp[msk])
    return E,np.concatenate([gx,gy,gt])
