import pandas as pd, numpy as np
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/cf0aa5129/fuente_A.csv');B=pd.read_csv('/tmp/e1/cf0aa5129/fuente_B.csv')
LA,yA=A.L.values*1.0,A.y.values;LB,yB=B.L.values*1.0,B.y.values
X=np.arange(30,151,10)*1.0
def wlc(L,c,P): return c*(2*P*L-2*P**2*(1-np.exp(-L/P)))
def frc(L,c,t):  # freely rotating chain, cos theta = t
    n=L; return c*n*((1+t)/(1-t) - 2*t*(1-t**n)/(n*(1-t)**2))
def cross(L,c,L0,a,q): # c L^a (1+(L/L0)^q)^((1-a)/q)
    return c*L**a*(1+(L/L0)**q)**((1-a)/q)
models={'wlc':(wlc,[1,5]),'frc':(frc,[1,0.8]),'cross':(cross,[1,10,2,1])}
for name,(f,p0) in models.items():
  # A only
  rA=least_squares(lambda p: np.log(f(LA,*p))-np.log(yA),p0)
  def res(p):
    k=p[-1];pp=p[:-1]
    return np.r_[np.log(f(LA,*pp))-np.log(yA), np.log(k*f(LB,*pp))-np.log(yB)]
  r=least_squares(res,list(rA.x)+[1.0])
  rs=res(r.x)
  print(name,'Aonly',rA.x,'rmsA',np.std(rA.fun))
  print(name,'joint',r.x,'rmsA',np.sqrt(np.mean(rs[:13]**2)),'rmsB',np.sqrt(np.mean(rs[13:]**2)))
  print(' predA',np.round(f(X,*rA.x),1))
  print(' predJ',np.round(f(X,*r.x[:-1]),1))
