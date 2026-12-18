import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
LX=np.arange(30,151,10.)
def f(L,a,b,xi,m): return a*L**b*(1+(L/xi)**m)**(-(b-1)/m)
rows=[]
for m in np.arange(1.1,3.01,0.05):
  def res(q):
    a,b,lxi=q
    return np.r_[np.log(f(LA,a,b,np.exp(lxi),m))-np.log(yA), np.log(f(LB,a,b,np.exp(lxi),m))-np.log(yB)]/0.005
  r=least_squares(res,[2.1,1.74,np.log(60)])
  rows.append((m,np.sum(r.fun**2),f(LX,r.x[0],r.x[1],np.exp(r.x[2]),m)))
chi=np.array([x[1] for x in rows]); w=np.exp(-(chi-chi.min())/2); w/=w.sum()
X=np.array([x[2] for x in rows]); mean1=(w[:,None]*X).sum(0)
print('k=1 chi2min',chi.min(),'m',(w*np.array([x[0] for x in rows])).sum());print(np.round(mean1,1))
mk=np.array(json.load(open('avg.json'))['mean'])
comb=0.5*(mean1+mk);print(np.round(comb,1)); print(np.round((mean1/mk-1)*100,2))
json.dump({'k1':mean1.tolist(),'comb':comb.tolist()},open('avg2.json','w'))
