import numpy as np, pandas as pd
from scipy.optimize import brentq, least_squares
from scipy.special import j0,j1,jn_zeros
c=pd.read_csv('corto.csv'); l=pd.read_csv('largo.csv'); z=pd.read_csv('zona_x.csv')
T=np.r_[c.t,l.t]; Y=np.r_[c.y,l.y]
N=3000
J0z=jn_zeros(0,N); J1z=np.r_[0,jn_zeros(1,N)]
def roots(shape,Bi):
    r=np.empty(N)
    for n in range(N):
        if shape=='slab':
            f=lambda x: x*np.sin(x)-Bi*np.cos(x); a,b=n*np.pi+1e-12,n*np.pi+np.pi/2-1e-12
        elif shape=='sph':
            f=lambda x: x*np.cos(x)-(1-Bi)*np.sin(x); a,b=n*np.pi+1e-9,(n+1)*np.pi-1e-9
        else:
            f=lambda x: x*j1(x)-Bi*j0(x); a,b=J1z[n]+1e-9,J0z[n]-1e-9
        r[n]=brentq(f,a,b,xtol=1e-14)
    return r
def surf(shape,Bi,tau,t):
    z_=roots(shape,Bi)
    if shape=='slab': C=4*np.sin(z_)/(2*z_+np.sin(2*z_))*np.cos(z_)
    elif shape=='sph': C=4*(np.sin(z_)-z_*np.cos(z_))/(2*z_-np.sin(2*z_))*np.sin(z_)/z_
    else: C=2*j1(z_)/(z_*(j0(z_)**2+j1(z_)**2))*j0(z_)
    return (C[None,:]*np.exp(-np.outer(t,z_**2)/tau)).sum(1), z_, C
res={}
for shape in ['slab','cyl','sph']:
    def r(p):
        th0,lBi,ltau=p
        return (th0*surf(shape,np.exp(lBi),np.exp(ltau),T)[0]-Y)/Y/0.003
    best=None
    for lBi in np.log([0.3,1,3,10]):
        # tau from rate: zeta1^2/tau=0.003075
        z1=roots(shape,np.exp(lBi))[0]; ltau=np.log(z1**2/0.003075)
        try:
            s=least_squares(r,[66,lBi,ltau],x_scale=[10,1,1])
        except Exception as e: print(e); continue
        if best is None or s.cost<best.cost: best=s
    s=best
    J=s.jac; cov=np.linalg.inv(J.T@J)
    print(shape, s.x, np.exp(s.x[1:]), 'chi2',2*s.cost, 'sd',np.sqrt(np.diag(cov)))
    res[shape]=(s,cov)
np.save('res.npy',{k:(v[0].x,v[1]) for k,v in res.items()},allow_pickle=True)
