import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
p=np.polyfit(LB,yB,1);print(np.round((yB/np.polyval(p,LB)-1)*100,2))
# fit B alone with forms
def f(L,a,b,xi,m): return a*L**b*(1+(L/xi)**m)**(-(b-1)/m)
for b in [1.7,1.75]:
 for m in [1,2,4]:
  for kfix in [None,1.0]:
   def res(q):
    a,lxi=q[0],q[1]; k=1 if kfix else q[2]
    return np.r_[np.log(f(LA,a,b,np.exp(lxi),m))-np.log(yA), np.log(k*f(LB,a,b,np.exp(lxi),m))-np.log(yB)]
   r=least_squares(res,[2,np.log(30)]+([] if kfix else [1]))
   a,lxi=r.x[:2]; k=1 if kfix else r.x[2]
   print('b',b,'m',m,'kfix',kfix,'a %.3f xi %.2f k %.3f'%(a,np.exp(lxi),k),'rmsA %.4f rmsB %.4f'%(r.fun[:13].std(),r.fun[13:].std()), 'X30 %.0f X80 %.0f X150 %.0f'%tuple(f(np.array([30,80,150.]),a,b,np.exp(lxi),m)))
