import numpy as np, sys, pickle
from scipy.optimize import minimize
sys.path.insert(0,'/tmp/e1/ca484b3e1')
from sq import *
z=pickle.load(open(sys.argv[1],'rb')); outf=sys.argv[2]
s0,_,mn=check(z); z[:N]-=mn[0]; z[N:2*N]-=mn[1]
x,y,t=unpack(z)
t=np.array([ (tt%(np.pi/2)) for tt in t])
up=(np.minimum(t,np.pi/2-t)<np.radians(1.0)); t[up]=0.002*np.random.default_rng(1).standard_normal(up.sum()); up[:]=False

z=np.concatenate([x,y,t])
bestS=9; bestZ=None
for rnd in range(int(sys.argv[3]) if len(sys.argv)>3 else 6):
    x,y,t=unpack(z)
    pairs=[]
    for a in range(N):
        for b in range(a+1,N):
            pass
            # choose best axis
            best=None
            for own in (0,1):
                for which in (0,1):
                    th=t[a] if own==0 else t[b]
                    ax=np.array([np.cos(th),np.sin(th)]) if which==0 else np.array([-np.sin(th),np.cos(th)])
                    d=np.array([x[a]-x[b],y[a]-y[b]])
                    dl=t[b]-t[a]
                    g=0.5*(abs(np.cos(dl))+abs(np.sin(dl)))
                    sep=abs(d@ax)-0.5-g
                    if best is None or sep>best[0]:
                        best=(sep,own,which,np.sign(d@ax),np.sign(np.cos(dl)),np.sign(np.sin(dl)))
            pairs.append((a,b)+best[1:])
    def cons(v):
        x,y,t=v[:N],v[N:2*N],v[2*N:3*N]; s=v[-1]
        out=[]
        for (a,b,own,which,sg,sc,ss) in pairs:
            th=t[a] if own==0 else t[b]
            ax=(np.cos(th),np.sin(th)) if which==0 else (-np.sin(th),np.cos(th))
            dl=t[b]-t[a]
            g=0.5*(np.abs(np.cos(dl))+np.abs(np.sin(dl)))
            out.append(sg*((x[a]-x[b])*ax[0]+(y[a]-y[b])*ax[1])-0.5-g)
        c=np.cos(t);sn=np.sin(t)
        e=0.5*(np.abs(c)+np.abs(sn))
        out+=list(x-e)+list(s-x-e)+list(y-e)+list(s-y-e)
        return np.array(out)
    v0=np.concatenate([z,[check(z)[0]+1e-9]])
    # bounds: fix upright angles
    TR=float(sys.argv[4]) if len(sys.argv)>4 else 0.01
    bnds=[(z[k]-TR,z[k]+TR) for k in range(2*N)]+[((0,0) if up[k] else (z[2*N+k]-TR,z[2*N+k]+TR)) for k in range(N)]+[(0,10)]
    r=minimize(lambda v:v[-1],v0,jac=lambda v:np.r_[np.zeros(3*N),1.0],method='SLSQP',constraints=[{'type':'ineq','fun':cons}],bounds=bnds,options={'maxiter':1000,'ftol':1e-16})
    from pmin import fix
    zc=fix(r.x[:3*N]); cs=check(zc)
    if cs[0]<bestS: bestS=cs[0]; bestZ=zc
    z=r.x[:3*N]
    print('fixed',cs[0],cs[1])
    print(rnd,r.message,r.x[-1],check(z)[:2],flush=True)
pickle.dump(bestZ,open(outf,'wb')); print('best',bestS)
