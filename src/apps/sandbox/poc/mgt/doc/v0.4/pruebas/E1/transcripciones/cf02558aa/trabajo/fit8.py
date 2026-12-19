import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
LX=np.arange(30,151,10.)
def f(L,a,b,xi,m): return a*L**b*(1+(L/xi)**m)**(-(b-1)/m)
rows=[]
for m in np.arange(1.1,3.01,0.05):
 for lk in np.arange(-0.5,0.31,0.025):
  k=np.exp(lk)
  def res(q):
    a,b,lxi=q
    return np.r_[np.log(f(LA,a,b,np.exp(lxi),m))-np.log(yA), np.log(k*f(LB,a,b,np.exp(lxi),m))-np.log(yB)]/0.005
  r=least_squares(res,[2.1,1.74,np.log(60)])
  rows.append((m,k,np.sum(r.fun**2),f(LX,r.x[0],r.x[1],np.exp(r.x[2]),m)))
chi=np.array([x[2] for x in rows]); w=np.exp(-(chi-chi.min())/2); w/=w.sum()
X=np.array([x[3] for x in rows])
mean=(w[:,None]*X).sum(0); sd=np.sqrt((w[:,None]*(X-mean)**2).sum(0))
ms=np.array([x[0] for x in rows]);ks=np.array([x[1] for x in rows])
print('chi2min',chi.min(),'m mean',(w*ms).sum(),'k mean',(w*ks).sum(),'k sd',np.sqrt((w*(ks-(w*ks).sum())**2).sum()))
print(np.round(mean,1));print(np.round(sd/mean*100,2))
# median-ish: minimize expected rel error -> weighted median per point
med=[]
for j in range(13):
  o=np.argsort(X[:,j]);c=np.cumsum(w[o]);med.append(X[o,j][np.searchsorted(c,0.5)])
print(np.round(med,1))
json.dump({'mean':mean.tolist(),'med':[float(v) for v in med]},open('avg.json','w'))
