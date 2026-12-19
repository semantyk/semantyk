import json, numpy as np, pandas as pd, scipy.stats as st
from scipy import integrate
from scipy.optimize import minimize
rows=[json.loads(l) for l in open('/tmp/e1/cd85a1da3/w/jac.jsonl')]
th0=np.array([21.0,0.1805,0.7639,0.045,0.1252])
base=[r for r in rows if np.allclose(r['th'],th0)][0]; y0=np.log(np.array(base['y']))
J=np.zeros((15,5))
for r in rows:
  d=np.array(r['th'])-th0
  if not np.any(d): continue
  i=np.argmax(np.abs(d)); J[:,i]=(np.log(r['y'])-y0)/d[i]
np.save('/tmp/e1/cd85a1da3/w/J.npy',J); np.save('/tmp/e1/cd85a1da3/w/y0.npy',y0)
u=pd.read_csv('/tmp/e1/cd85a1da3/muestra_u.csv').u.values
v=pd.read_csv('/tmp/e1/cd85a1da3/muestra_v.csv').v.values
def gam(m,s): kk=(m/s)**2; return st.gamma(kk,scale=m/kk)
def nll_samples(th):
  k,p,m1,s1,s2=th
  if not(0<p<1 and s1>0 and s2>0 and k>0): return 1e9
  m2=(1-(1-p)*m1)/p
  a=-st.gamma(k,scale=1/k).logpdf(u).sum()
  b=-np.log((1-p)*gam(m1,s1).pdf(v)+p*gam(m2,s2).pdf(v)).sum()
  return a+b
def low(th,rho):
  k,p,m1,s1,s2=th; m2=(1-(1-p)*m1)/p; U=st.gamma(k,scale=1/k)
  E1=E2=P=0
  for w,Vd in [(1-p,gam(m1,s1)),(p,gam(m2,s2))]:
    top=Vd.ppf(1-1e-14); ub=rho*top
    P+=w*integrate.quad(lambda x:U.pdf(x)*Vd.sf(x/rho),0,ub,limit=100)[0]
    E1+=w*integrate.quad(lambda x:U.pdf(x)*Vd.expect(lambda t:t-x/rho,lb=x/rho,ub=top),0,ub,limit=100)[0]
    E2+=w*integrate.quad(lambda x:U.pdf(x)*Vd.expect(lambda t:(t-x/rho)**2,lb=x/rho,ub=top),0,ub,limit=100)[0]
  return P,E1,E2
N=1e7
L0=np.load('/tmp/e1/cd85a1da3/w/L0.npy'); LJ=np.load('/tmp/e1/cd85a1da3/w/LJ.npy')
def lowlin(th,rho):
  q=np.exp(L0+LJ@(np.array(th)-th0))
  return (q[0],q[1],q[2]) if rho==0.15 else (q[3],0,0)
def nll_low(th):
  P,E1,E2=lowlin(th,0.15); lam=P*N; mu=E1/P; e2=E2/P
  cv2=e2/(lam*mu*mu)
  yobs=2.3172e-07
  # log-normal approx on total
  s=np.sqrt(np.log(1+cv2)); m=np.log(lam*mu/N)-s*s/2
  a=-st.norm(m,s).logpdf(np.log(yobs))
  P2,_,_=lowlin(th,0.11)
  return a+P2*N  # zero events at 0.11
Hobs=np.log(np.array([1.2484,1.616,2.2719,2.7695]))
Hse=np.array([0.0023,0.0035,0.006,0.008])
def nll_high(th):
  pred=y0[11:]+J[11:]@(np.array(th)-th0)
  return 0.5*(((pred-Hobs)/Hse)**2).sum()
def tot(th,use_high=True,use_low=True):
  return nll_samples(th)+(nll_low(th) if use_low else 0)+(nll_high(th) if use_high else 0)
import sys
for uh,ul in [(False,False),(False,True),(True,True)]:
  r=minimize(lambda t:tot(t,uh,ul),th0,method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-7,'fatol':1e-8})
  th=r.x
  pz=np.exp(y0[:11]+J[:11]@(th-th0)); ph=np.exp(y0[11:]+J[11:]@(th-th0))
  print(uh,ul,r.fun,np.round(th,5),'m2',(1-(1-th[1])*th[2])/th[1])
  print('  zone',np.round(pz,5)); print('  high',np.round(ph,4))
  np.save(f'/tmp/e1/cd85a1da3/w/th_{int(uh)}{int(ul)}.npy',th)
