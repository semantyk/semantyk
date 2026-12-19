import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c1cb7b7ce/fuente_A.csv');B=pd.read_csv('/tmp/e1/c1cb7b7ce/fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
Z=np.arange(30,151,10.)
def f2(L,p):
    a,al,xi,k=np.exp(p[0]),p[1],np.exp(p[2]),np.exp(p[3])
    return a*L**al*(1+(L/xi)**k)**((1-al)/k)
def f3(L,p):
    a,al,xi,k,be=np.exp(p[0]),p[1],np.exp(p[2]),np.exp(p[3]),p[4]
    return a*L**al*(1+(L/xi)**k)**((be-al)/k)
for name,f,p0 in [('f2',f2,[0.9,1.74,4,0]),('f3',f3,[0.9,1.72,4,-0.5,1.01])]:
  for lc in np.linspace(-0.6,0.6,13):
    def res(p): return np.concatenate([np.log(f(LA,p)/yA),np.log(np.exp(lc)*f(LB,p)/yB)])/0.005
    best=None
    for k0 in [-1.5,-0.7,0,0.7,1.5]:
      for x0 in [2,3,4,5,6]:
        q=list(p0);q[2]=x0;q[3]=k0
        try: s=least_squares(res,q)
        except Exception: continue
        if best is None or s.cost<best.cost: best=s
    print(name,'c=%.3f chi2=%.1f'%(np.exp(lc),2*best.cost),np.round(best.x,3),np.round(f(Z,best.x)[[0,6,12]],0))
