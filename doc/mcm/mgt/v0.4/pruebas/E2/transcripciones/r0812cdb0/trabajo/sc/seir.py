import pandas as pd,numpy as np,json,sys
from scipy.optimize import minimize,brentq
from scipy.integrate import solve_ivp
d=pd.read_csv('/tmp/e2/r0812cdb0/temprana.csv')
inc=d.nuevos.values.astype(float); y=d.activos.values.astype(float)
N=164149.; Z=114175.
def R0_from(z): return -np.log(1-z)/z
def sim(R0,L,kE,D,kI,seed,t0,tmax=260,seedI=False):
    beta=R0/D; a=kE/L; g=kI/D
    def f(t,x):
        S=x[0]; E=x[1:1+kE]; I=x[1+kE:1+kE+kI]
        lam=beta*I.sum()*S/N
        dx=np.zeros_like(x); dx[0]=-lam
        dE=np.zeros(kE); dE[0]=lam-a*E[0]
        for i in range(1,kE): dE[i]=a*E[i-1]-a*E[i]
        dI=np.zeros(kI); dI[0]=a*E[-1]-g*I[0]
        for i in range(1,kI): dI[i]=g*I[i-1]-g*I[i]
        dx[1:1+kE]=dE; dx[1+kE:1+kE+kI]=dI; dx[-1]=a*E[-1]  # cumulative entries to active
        return dx
    x0=np.zeros(2+kE+kI); x0[0]=N-seed
    if seedI: x0[1+kE]=seed
    else: x0[1]=seed
    ts=np.arange(0,tmax+1)
    sol=solve_ivp(f,(t0,tmax),x0,t_eval=ts[ts>=t0] if t0<=0 else None,dense_output=True,rtol=1e-8,atol=1e-6,method='LSODA')
    X=sol.sol(ts.astype(float)) if True else None
    X[:, ts<t0]=0
    act=X[1+kE:1+kE+kI].sum(0); cum=X[-1]
    newd=np.diff(cum,prepend=0.)
    return ts,act,newd,cum,X[0]
def nll(p,R0,kE,D,kI,seedI=False):
    L=np.exp(p[0]); seed=np.exp(p[1]); t0=p[2]
    if not (-40<t0<5): return 1e9
    ts,act,nw,cum,S=sim(R0,L,kE,D,kI,seed,t0,tmax=72,seedI=seedI)
    ma=act[1:73]; mn=nw[1:73]
    return np.sum((y-ma)**2/np.maximum(ma,1))+np.sum((inc-mn)**2/np.maximum(mn,1))
if __name__=='__main__':
    z=Z/N; R0=R0_from(z); print('R0',R0)
    for kI,D in [(2,6.35),(1,6.87),(3,6.2)]:
      for kE in [1,2,4]:
        best=None
        for L0 in [3,6,10]:
          for t00 in [-10,0]:
            r=minimize(nll,[np.log(L0),np.log(5),t00],args=(R0,kE,D,kI),method='Nelder-Mead',options={'maxiter':600,'xatol':1e-4,'fatol':1e-3})
            if best is None or r.fun<best.fun: best=r
        L,seed,t0=np.exp(best.x[0]),np.exp(best.x[1]),best.x[2]
        ts,act,nw,cum,S=sim(R0,L,kE,D,kI,seed,t0)
        print(kI,D,kE,'L=%.2f seed=%.1f t0=%.1f nll=%.1f'%(L,seed,t0,best.fun),'final',round(cum[-1]),'peak',ts[np.argmax(act)],round(act.max()))
        sys.stdout.flush()
