import numpy as np,pandas as pd,json,sys
from scipy.integrate import solve_ivp
from scipy.optimize import minimize, brentq
from scipy.special import gammaln
d=pd.read_csv('/tmp/e2/ra3f70a94/temprana.csv')
N=164149.; Z=114175/N
def R0_of(z): return -np.log(1-z)/z
def sim(p,kE,kI,R0,tmax=230):
    L,D,lseed,frac=p
    seed=np.exp(lseed)
    gam=kI/D; beta=R0/D
    nE=kE; 
    def f(t,x):
        S=x[0]; E=x[1:1+nE]; I=x[1+nE:1+nE+kI]
        It=I.sum()
        inf=beta*S*It/N
        dx=np.zeros_like(x); dx[0]=-inf
        if nE>0:
            sig=nE/L
            dx[1]=inf-sig*E[0]
            for i in range(1,nE): dx[1+i]=sig*(E[i-1]-E[i])
            into=sig*E[-1]
        else: into=inf
        dx[1+nE]=into-gam*I[0]
        for i in range(1,kI): dx[1+nE+i]=gam*(I[i-1]-I[i])
        dx[-1]=into  # cumulative actives
        return dx
    x0=np.zeros(1+nE+kI+1)
    # seed split: frac in E (first stage), rest in I
    if nE>0:
        x0[1]=seed*frac; x0[1+nE]=seed*(1-frac)
    else: x0[1+nE]=seed
    x0[0]=N-seed
    ts=np.arange(0,tmax+1)
    s=solve_ivp(f,(0,tmax),x0,t_eval=ts,rtol=1e-8,atol=1e-8,method='LSODA')
    X=s.y
    y=X[1+nE:1+nE+kI].sum(0); C=X[-1]
    return ts,y,np.diff(C,prepend=0)
def nll(p,kE,kI,R0,k):
    if p[0]<=0.05 or p[1]<=0.3 or not(0<=p[3]<=1): return 1e12
    ts,y,inc=sim(p,kE,kI,R0,72)
    t=d.t.values
    out=0
    for obs,mu in [(d.activos.values,y[t]),(d.nuevos.values,inc[t])]:
        mu=np.maximum(mu,1e-6)
        out-= (gammaln(obs+k)-gammaln(k)-gammaln(obs+1)+k*np.log(k/(k+mu))+obs*np.log(mu/(k+mu))).sum()
    return out
if __name__=='__main__':
    R0=R0_of(Z)
    res=[]
    for kE in [0,1,2,3]:
        for kI in [1,2,3]:
            best=None
            for L0 in ([1.0] if kE==0 else [2,5,8]):
                for D0 in [4,7,10]:
                    p0=[L0,D0,np.log(15),0.5]
                    r=minimize(lambda p:nll(p,kE,kI,R0,50.),p0,method='Nelder-Mead',options={'maxiter':3000,'xatol':1e-4,'fatol':1e-4})
                    if best is None or r.fun<best.fun: best=r
            print(kE,kI,round(best.fun,2),np.round(best.x,3),flush=True)
