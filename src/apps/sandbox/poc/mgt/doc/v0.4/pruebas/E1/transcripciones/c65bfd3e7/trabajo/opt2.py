import numpy as np, sys
from scipy.optimize import minimize
N=17
I,J=np.triu_indices(N,1)
P=len(I); ar=np.arange(P)
loc=np.array([[1,1],[-1,1],[-1,-1],[1,-1]])*0.5
def verts(p):
    x,y,t=p[0::3],p[1::3],p[2::3]
    c,s=np.cos(t),np.sin(t)
    vx=x[:,None]+loc[None,:,0]*c[:,None]-loc[None,:,1]*s[:,None]
    vy=y[:,None]+loc[None,:,0]*s[:,None]+loc[None,:,1]*c[:,None]
    return x,y,vx,vy,c,s
def eg(p,S,w=1.0):
    x,y,vx,vy,c,s=verts(p)
    g=np.zeros(3*N)
    e=0.0
    # containment
    for V,off in ((vx,0),(vy,1)):
        lo=np.maximum(-V,0); hi=np.maximum(V-S,0)
        e+=np.sum(lo**2+hi**2)
        d=-2*lo+2*hi  # dE/dV  (N,4)
        g[off::3]+=d.sum(1)
        # dV/dtheta: dvx=-(vy-y), dvy=(vx-x)
        if off==0: g[2::3]+=np.sum(d*(-(vy-y[:,None])),1)
        else: g[2::3]+=np.sum(d*(vx-x[:,None]),1)
    ax=np.stack([np.stack([c,s],1),np.stack([-s,c],1)],1) # N,2,2
    best=np.full(P,np.inf); info=[None]*4
    cands=[]
    for A,B in ((I,J),(J,I)):
        for k in range(2):
            a=ax[A,k]
            pa=vx[A]*a[:,0:1]+vy[A]*a[:,1:2]
            pb=vx[B]*a[:,0:1]+vy[B]*a[:,1:2]
            ia_max=pa.argmax(1); ia_min=pa.argmin(1); ib_max=pb.argmax(1); ib_min=pb.argmin(1)
            amax=pa[ar,ia_max]; amin=pa[ar,ia_min]; bmax=pb[ar,ib_max]; bmin=pb[ar,ib_min]
            # ov = min(amax,bmax)-max(amin,bmin)
            ov=np.minimum(amax,bmax)-np.maximum(amin,bmin)
            # sides: upper term from A if amax<bmax
            upA=amax<bmax; loA=amin>bmin
            cands.append((A,B,k,a,ov,upA,loA,ia_max,ia_min,ib_max,ib_min))
    ovs=np.stack([cc[4] for cc in cands],0)
    ch=ovs.argmin(0); pen=ovs[ch,ar]
    act=pen>0
    e*=w
    g*=w
    e+=np.sum(pen[act]**2)
    for ci,(A,B,k,a,ov,upA,loA,iamx,iamn,ibmx,ibmn) in enumerate(cands):
        m=act&(ch==ci)
        if not m.any(): continue
        coef=2*pen[m]
        Am=A[m]; Bm=B[m]; am=a[m]
        # terms: +up vertex projection, -lo vertex projection
        for sign,useA,ia,ib in ((1,upA[m],iamx[m],ibmx[m]),(-1,loA[m],iamn[m],ibmn[m])):
            sq=np.where(useA,Am,Bm); vi=np.where(useA,ia,ib)
            Vx=vx[sq,vi]; Vy=vy[sq,vi]
            cf=sign*coef
            # dv * a
            np.add.at(g,3*sq,cf*am[:,0]); np.add.at(g,3*sq+1,cf*am[:,1])
            np.add.at(g,3*sq+2,cf*((-(Vy-y[sq]))*am[:,0]+(Vx-x[sq])*am[:,1]))
            # v * da  (axis owned by Am): da = (-a_y, a_x)
            np.add.at(g,3*Am+2,cf*(Vx*(-am[:,1])+Vy*am[:,0]))
    return e,g
def solve(p,S,it=5000):
    r=minimize(lambda q:eg(q,S),p,jac=True,method='L-BFGS-B',options={'maxiter':it,'ftol':1e-22,'gtol':1e-16,'maxcor':30})
    return r.x,r.fun
def maxpen(p,S):
    x,y,vx,vy,c,s=verts(p)
    return eg(p,S)[0]
if __name__=='__main__':
    rng=np.random.default_rng(0)
    p=rng.uniform(0,4,3*N); S=4.5
    e,g=eg(p,S)
    gn=np.zeros_like(p)
    for i in range(len(p)):
        q=p.copy(); q[i]+=1e-6; gn[i]=(eg(q,S)[0]-e)/1e-6
    print(e,np.abs(g-gn).max(),np.abs(g).max())
