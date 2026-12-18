import numpy as np, pandas as pd, scipy.stats as st
from scipy.optimize import minimize
v=pd.read_csv('/tmp/e1/cd85a1da3/muestra_v.csv').v.values
u=pd.read_csv('/tmp/e1/cd85a1da3/muestra_u.csv').u.values
for fam in ['norm','gamma','lognorm']:
  def comp(m,s):
    if fam=='norm': return st.norm(m,s)
    if fam=='gamma': k=(m/s)**2; return st.gamma(k,scale=m/k)
    sl=np.sqrt(np.log(1+(s/m)**2)); return st.lognorm(sl,scale=m*np.exp(-sl*sl/2))
  def nll(t, constr=False):
    p=1/(1+np.exp(-t[0])); m1,s1,m2,s2=t[1],np.exp(t[2]),t[3],np.exp(t[4])
    if constr: m2=(1-(1-p)*m1)/p
    return -np.log((1-p)*comp(m1,s1).pdf(v)+p*comp(m2,s2).pdf(v)).sum()
  t0=[np.log(.21/.79),0.764,np.log(.045),2.074,np.log(.127)]
  r=minimize(nll,t0,method='Nelder-Mead',options={'maxiter':20000,'xatol':1e-8,'fatol':1e-10})
  t=r.x;p=1/(1+np.exp(-t[0]))
  print(fam,'free',r.fun,p,t[1],np.exp(t[2]),t[3],np.exp(t[4]),'mean',(1-p)*t[1]+p*t[3])
  r2=minimize(lambda t:nll(t,True),t0,method='Nelder-Mead',options={'maxiter':20000,'xatol':1e-8,'fatol':1e-10})
  t=r2.x;p=1/(1+np.exp(-t[0])); m2=(1-(1-p)*t[1])/p
  print(fam,'constr',r2.fun,p,t[1],np.exp(t[2]),m2,np.exp(t[4]))
# U gamma fit
for k in [None]:
  a,loc,sc=st.gamma.fit(u,floc=0); print('U gamma free',a,a*sc)
  r=minimize(lambda t:-st.gamma(np.exp(t[0]),scale=np.exp(-t[0])).logpdf(u).sum(),[3.]); print('U gamma mean1 k=',np.exp(r.x))
