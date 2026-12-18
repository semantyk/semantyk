import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
from scipy.integrate import solve_ivp
d=pd.read_csv('temprana.csv'); N=164149; FT=114175
t=d.t.values; y=d.activos.values; n=d.nuevos.values
zx=pd.read_csv('zona_x.csv').t.values
def sim(p,T):
  lb,ls,lg,lE0=p; b,s,g,E0=np.exp([lb,ls,lg,lE0])
  def f(tt,u):
    S,E,I,C=u; inf=b*S*I/N
    return [-inf,inf-s*E,s*E-g*I,s*E]
  sol=solve_ivp(f,[0,T],[N-E0,E0,0,0],dense_output=True,rtol=1e-8,atol=1e-8,method='LSODA')
  return sol
def res(p,wF=1.0):
  sol=sim(p,800)
  U=sol.sol(np.r_[t-1,t]); C0=U[3,:len(t)]; C1=U[3,len(t):]; I=U[2,len(t):]
  nm=np.maximum(C1-C0,1e-6)
  r1=(np.log(np.maximum(I,1e-6))-np.log(y))/0.12
  r2=(np.log(nm)-np.log(n))/0.2
  Cf=sol.sol(800)[3]
  r3=wF*(Cf-FT)/(0.005*FT)
  return np.r_[r1,r2,r3]
best=None
for s0 in [0.1,0.2,0.5,2.0]:
  for g0 in [0.07,0.14,0.2]:
    p0=np.log([0.2,s0,g0,20])
    try:
      o=least_squares(res,p0)
    except Exception as e: continue
    if best is None or o.cost<best.cost: best=o
    print(s0,g0,o.cost,np.exp(o.x))
p=best.x; print('best',best.cost,np.exp(p), 'R0',np.exp(p[0]-p[2]))
sol=sim(p,800); print('final',sol.sol(800)[3])
tt=np.arange(0,300); I=sol.sol(tt)[2]; print('peak',tt[I.argmax()],I.max())
print({int(z):round(float(sol.sol(z)[2]),1) for z in zx})
np.save('best.npy',p)
