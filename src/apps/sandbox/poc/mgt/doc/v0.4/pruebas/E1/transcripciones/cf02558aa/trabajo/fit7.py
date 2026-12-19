import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.special import gammainc, gamma
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
LX=np.arange(30,151,10.)
def cont(L,c,eta,xi):
  # 2 int_0^L (L-r) r^-eta e^{-r/xi} dr
  s1=1-eta; s2=2-eta
  I1=xi**s1*gamma(s1)*gammainc(s1,L/xi)
  I2=xi**s2*gamma(s2)*gammainc(s2,L/xi)
  return c*2*(L*I1-I2)
def disc(L,c,eta,xi):
  out=[]
  for l in L.astype(int):
    r=np.arange(1,l); out.append(c*(l+2*np.sum((l-r)*r**(-eta)*np.exp(-r/xi))))
  return np.array(out)
def g2(L,c,eta,xi,p):
  # stretched / gaussian cutoff variant
  r=None
  out=[]
  for l in L.astype(int):
    r=np.arange(1,l); out.append(c*(l+2*np.sum((l-r)*r**(-eta)*np.exp(-(r/xi)**p))))
  return np.array(out)
for name,f,p0 in [('cont',cont,[1,0.3,50]),('disc',disc,[1,0.3,50]),('g2',g2,[1,0.3,50,1])]:
 for kfix in [None,1.0]:
  n=len(p0)
  def res(q):
    k=kfix if kfix else np.exp(q[-1]); p=q[:n]
    return np.r_[np.log(f(LA,*p))-np.log(yA), np.log(k*f(LB,*p))-np.log(yB)]/0.005
  r=least_squares(res,p0+([] if kfix else [0]),bounds=([0,0,1]+([0.2] if n==4 else [])+([] if kfix else [-2]),[100,0.99,1e4]+([10] if n==4 else [])+([] if kfix else [2])))
  p=r.x[:n];k=kfix if kfix else np.exp(r.x[-1])
  print(name,kfix,np.round(p,4),'k %.3f chi2 %.1f'%(k,np.sum(r.fun**2)),'chiA %.1f chiB %.1f'%(np.sum(r.fun[:13]**2),np.sum(r.fun[13:]**2)),np.round(f(LX,*p)))
