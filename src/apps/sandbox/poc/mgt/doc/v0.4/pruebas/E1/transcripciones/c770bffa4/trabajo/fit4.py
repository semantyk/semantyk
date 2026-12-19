import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
La,ya=A.L.values.astype(float),A.y.values;Lb,yb=B.L.values.astype(float),B.y.values
s=0.005; Lx=np.arange(30,151,10.)
def model(p,L):
    la,al,lxi,lm,be=p[:5]; m=np.exp(lm); xi=np.exp(lxi)
    return la+al*np.log(L)+(be-al)/m*np.log1p((L/xi)**m)
for fb in [1.0,None]:
  print('beta',fb)
  for k in [0.6,0.8,0.9,1.0,1.1,1.25,1.5,2,2.4,3]:
    lk=np.log(k)
    def res(p):
        q=list(p[:4])+[fb if fb is not None else p[4]]
        return np.r_[(model(q,La)-np.log(ya))/s,(model(q,Lb)+lk-np.log(yb))/s]
    bestc=None
    for m0 in [0.7,1.5,3,8]:
      for xi0 in [20,60,150]:
        p0=[np.log(2.55),1.7,np.log(xi0/k**1.4),np.log(m0)]+([1.0] if fb is None else [])
        try: r=least_squares(res,p0)
        except Exception: continue
        if bestc is None or r.cost<bestc.cost: bestc=r
    r=bestc; q=list(r.x[:4])+[fb if fb is not None else r.x[4]]
    print(k,round(r.cost*2,2),'xi=%.1f m=%.2f be=%.4f'%(np.exp(r.x[2]),np.exp(r.x[3]),q[4]),np.round(np.exp(model(q,Lx[[0,3,6,9,12]])),0))
