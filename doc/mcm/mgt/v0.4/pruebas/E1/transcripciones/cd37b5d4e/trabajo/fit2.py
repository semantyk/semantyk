import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA=A.L.values.astype(float);yA=A.y.values;LB=B.L.values.astype(float);yB=B.y.values
L=np.r_[LA,LB];y=np.r_[yA,yB];isB=np.r_[np.zeros(len(LA)),np.ones(len(LB))]
X=np.arange(30,151,10.)
def f(p,L):
    a,b,lx,k=p; xi=np.exp(lx)
    return np.log(a)+b*np.log(L)-(b-1)/k*np.log1p((L/xi)**k)
sig=0.005
best=[]
for scale in [False,True]:
  for k0 in [0.5,1,2,4,8]:
   for lx0 in [2,3,4,5]:
    p0=[2.5,1.7,lx0,k0]+([0.] if scale else [])
    def r(p):
        m=f(p[:4],L)+(p[4]*isB if scale else 0)
        return (m-np.log(y))/sig
    try:
      s=least_squares(r,p0,bounds=([1e-3,1.0,0,0.1]+([-2] if scale else []),[100,3,8,50]+([2] if scale else [])),max_nfev=20000)
    except Exception as e: continue
    best.append((scale,2*s.cost,s.x,np.exp(f(s.x[:4],X))))
for scale in [False,True]:
  bs=sorted([b for b in best if b[0]==scale],key=lambda t:t[1])
  for b in bs[:4]:
    print(scale,round(b[1],2),np.round(b[2],4));print('   ',np.round(b[3],0))
