import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.integrate import solve_ivp
d=pd.read_csv('temprana.csv'); N=164149; FT=114175
t=d.t.values; y=d.activos.values; n=d.nuevos.values
zx=pd.read_csv('zona_x.csv').t.values
def sim(p,T,k):
  b,s,g,E0=np.exp(p)
  def f(tt,u):
    S=u[0];E=u[1:1+k];I=u[1+k:1+2*k];C=u[-1]
    It=I.sum(); inf=b*S*It/N
    dE=np.empty(k);dI=np.empty(k)
    dE[0]=inf-k*s*E[0]; dE[1:]=k*s*(E[:-1]-E[1:])
    dI[0]=k*s*E[-1]-k*g*I[0]; dI[1:]=k*g*(I[:-1]-I[1:])
    return np.r_[-inf,dE,dI,k*s*E[-1]]
  u0=np.zeros(2+2*k); u0[0]=N-E0; u0[1]=E0
  return solve_ivp(f,[0,T],u0,dense_output=True,rtol=1e-8,atol=1e-8,method='LSODA')
def pred(p,k,tt):
  U=sim(p,800,k).sol(tt); return U[1+k:1+2*k].sum(0)
def res(p,k):
  sol=sim(p,800,k)
  U=sol.sol(np.r_[t-1,t]); C0=U[-1,:len(t)]; C1=U[-1,len(t):]; I=U[1+k:1+2*k,len(t):].sum(0)
  nm=np.maximum(C1-C0,1e-6)
  return np.r_[(np.log(np.maximum(I,1e-6))-np.log(y))/0.12,(np.log(nm)-np.log(n))/0.2,(sol.sol(800)[-1]-FT)/(0.005*FT)]
for k in [1,2,3]:
  o=least_squares(res,np.log([0.25,0.2,0.14,70]),args=(k,))
  P=np.exp(o.x); I=pred(o.x,k,zx)
  J=o.jac; dof=len(o.fun)-4; s2=2*o.cost/dof
  cov=np.linalg.inv(J.T@J)*s2
  sims=np.array([pred(np.random.multivariate_normal(o.x,cov),k,zx) for _ in range(60)])
  print(k,round(o.cost,2),P,'R0',P[0]/P[2],'s2',round(s2,2))
  print(' y',np.round(I).astype(int).tolist())
  print(' sd',np.round(sims.std(0)).astype(int).tolist())
  np.save(f'pk{k}.npy',np.vstack([I,sims.std(0)]))
