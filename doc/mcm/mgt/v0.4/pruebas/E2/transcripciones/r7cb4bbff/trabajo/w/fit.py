import numpy as np, pandas as pd, sys, json
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
d=pd.read_csv('temprana.csv'); N=164149; F=114175; Fsd=0.005*F
t=d.t.values; A=d.activos.values.astype(float); Nw=d.nuevos.values.astype(float)
def rhs(tt,x,beta,sig,gam,m,k):
    S=x[0]; E=x[1:1+m]; I=x[1+m:1+m+k]; Itot=I.sum()
    inf=beta*S*Itot/N
    dx=np.zeros_like(x); dx[0]=-inf
    if m>0:
        dx[1]=inf-m*sig*E[0]
        for j in range(1,m): dx[1+j]=m*sig*(E[j-1]-E[j])
        into=m*sig*E[-1]
    else: into=inf
    dx[1+m]=into-k*gam*I[0]
    for j in range(1,k): dx[1+m+j]=k*gam*(I[j-1]-I[j])
    dx[-1]=into  # cumulative into active
    return dx
def sim(p,m,k,tmax=72,teval=None):
    lb,lsig,lg,lI0,lE0=p
    beta=np.exp(lb); sig=np.exp(lsig); gam=np.exp(lg); I0=np.exp(lI0); E0=np.exp(lE0) if m>0 else 0
    x0=np.zeros(1+m+k+1); x0[0]=N-I0-E0
    if m>0: x0[1:1+m]=E0/m
    x0[1+m:1+m+k]=I0/k
    te=np.arange(0,tmax+1) if teval is None else teval
    s=solve_ivp(rhs,(0,te[-1]),x0,t_eval=te,args=(beta,sig,gam,m,k),rtol=1e-8,atol=1e-6,method='LSODA')
    X=s.y; act=X[1+m:1+m+k].sum(0); cum=X[-1]
    return te,act,cum,X
def final(p,m,k):
    te,act,cum,X=sim(p,m,k,tmax=1500)
    return cum[-1]+ (np.exp(p[4]) if m>0 else 0)*0  # cum counts entries to active (incl. from E0); I0 initial counted separately
def resid(p,m,k,phi):
    te,act,cum,X=sim(p,m,k,tmax=72)
    mu_a=np.maximum(act[1:],1e-3); mu_n=np.maximum(np.diff(cum),1e-3)
    r1=(A-mu_a)/np.sqrt(phi*mu_a); r2=(Nw-mu_n)/np.sqrt(phi*mu_n)
    tot=final(p,m,k)+np.exp(p[3])
    r3=(tot-F)/Fsd
    return np.concatenate([r1,r2,[r3]])
m=int(sys.argv[1]); k=int(sys.argv[2])
best=None
for g0 in [0.1,0.2,0.33]:
  for s0 in [0.2,0.5]:
    R0=1.71; p0=[np.log(R0*g0),np.log(s0),np.log(g0),np.log(10),np.log(10)]
    phi=2.0
    try:
      for it in range(3):
        res=least_squares(resid,p0,args=(m,k,phi),method='lm' if False else 'trf',max_nfev=400)
        rr=res.fun[:-1]; phi=max(1.0,phi*np.mean(rr**2)); p0=res.x
      cost=np.sum(res.fun**2)
      # loglik-ish: sum r^2/... compare via chi2 with phi
      ll=-0.5*np.sum(res.fun[:-1]**2)-0.5*res.fun[-1]**2
      sse=np.sum(res.fun[:-1]**2)*phi
      if best is None or sse<best[0]: best=(sse,res.x,phi,res.fun[-1])
    except Exception as e: print('err',e)
sse,p,phi,rf=best
beta,sig,gam=np.exp(p[:3])
print(f"m={m} k={k} sse={sse:.1f} phi={phi:.2f} beta={beta:.4f} sig={sig:.4f} gam={gam:.4f} R0={beta/gam:.3f} I0={np.exp(p[3]):.1f} E0={np.exp(p[4]):.1f} finres={rf:.2f}")
zx=pd.read_csv('zona_x.csv').t.values
te,act,cum,X=sim(p,m,k,teval=np.concatenate([[0],zx]).astype(float))
print(json.dumps({int(a):round(float(b),1) for a,b in zip(zx,act[1:])}))
np.save(f'w/p_{m}_{k}.npy',np.concatenate([p,[phi,sse]]))
