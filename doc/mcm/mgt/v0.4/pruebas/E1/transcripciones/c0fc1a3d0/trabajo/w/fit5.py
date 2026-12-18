import pandas as pd,numpy as np
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c0fc1a3d0/fuente_A.csv');B=pd.read_csv('/tmp/e1/c0fc1a3d0/fuente_B.csv')
La,ya=A.L.values.astype(float),A.y.values;Lb,yb=B.L.values.astype(float),B.y.values
Lx=np.arange(30,151,10.)
# symmetric log-log crossover: y = (A1 L^a)^{?}: use form y = c L^a (1+(L/b)^n)^(-(a-m)/n)
def cr(L,lc,a,m,b,n): return np.exp(lc+a*np.log(L)-(a-m)/n*np.log1p((L/b)**n))
out=[]
for n in [1.2,1.5,1.75,2,2.5,3,4,6,10,20]:
  for mfix in [None,1.0]:
    def res(p):
        m=mfix if mfix is not None else p[2]
        lc,a=p[0],p[1]; b=p[-1]
        return np.log(np.concatenate([cr(La,lc,a,m,b,n)/ya,cr(Lb,lc,a,m,b,n)/yb]))/0.005
    p0=[0.75,1.72]+([1.0] if mfix is None else [])+[60]
    r=least_squares(res,p0)
    pr=cr(Lx,r.x[0],r.x[1],mfix if mfix is not None else r.x[2],r.x[-1],n)
    print(n,mfix,round(2*r.cost,1),np.round(r.x,3),np.round(pr[[0,2,4,6,8,10,12]],0))
