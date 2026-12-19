import pandas as pd,numpy as np
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c0fc1a3d0/fuente_A.csv');B=pd.read_csv('/tmp/e1/c0fc1a3d0/fuente_B.csv')
La,ya=A.L.values.astype(float),A.y.values;Lb,yb=B.L.values.astype(float),B.y.values
Lx=np.arange(30,151,10.)
def cr(L,c,a,b,n,m=1.0): return c*L**a/(1+(L/b)**n)**((a-m)/n)
def fitk(k,n=None,m=1.0):
    best=None
    for b0 in [10,30,60,100,200]:
      for n0 in ([0.5,1,2,4] if n is None else [n]):
        def res(p):
            q=list(p[:3])+[p[3] if n is None else n]
            return np.concatenate([(cr(La,*q,m)-ya)/ya,(k*cr(Lb,*q,m)-yb)/yb])/0.005
        p0=[2,1.72,b0]+([n0] if n is None else [])
        lo=[0,1,1]+([0.05] if n is None else []);hi=[np.inf,3,1e4]+([30] if n is None else [])
        try: r=least_squares(res,p0,bounds=(lo,hi))
        except: continue
        if best is None or r.cost<best.cost: best=r
    q=list(best.x[:3])+[best.x[3] if n is None else n]
    return 2*best.cost,q
for k in [0.8,0.85,0.9,0.94,1.0,1.05,1.1,1.2,1.3]:
    c2,q=fitk(k)
    print(k,round(c2,1),np.round(q,3),np.round(cr(Lx,*q),0)[[0,6,12]])
print('fixed n, k=1 & free')
for n in [0.5,0.72,1,1.5,2,3,5,10]:
    c2,q=fitk(1.0,n)
    print(n,round(c2,1),np.round(q,3),np.round(cr(Lx,*q),0)[[0,6,12]])
