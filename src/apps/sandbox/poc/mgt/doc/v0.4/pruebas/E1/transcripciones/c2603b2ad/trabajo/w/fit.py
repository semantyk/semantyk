import numpy as np, pandas as pd
from scipy.optimize import curve_fit
A=pd.read_csv('../regimen_A.csv');B=pd.read_csv('../regimen_B.csv')
xa,ya=A.x.values,A.y.values; xb,yb=B.x.values,B.y.values
def fA(x,c0,c1,a0,a1,w,p): return c0+c1*x+(a0+a1*x)*np.sin(w*x+p)
best=None
for w0 in np.linspace(1,4,31):
  for p0 in np.linspace(0,6,7):
    try:
      p,_=curve_fit(fA,xa,ya,p0=[2.7,0,0.6,0,w0,p0],maxfev=5000)
      r=np.sqrt(np.mean((fA(xa,*p)-ya)**2))
      if best is None or r<best[0]: best=(r,p)
    except: pass
print('A fit',best)
r,p=best
print('A model at B overlap', [(x,round(fA(x,*p),3),y) for x,y in zip(xb[:6],yb[:6])])
def fB(x,c,b,t): return c+b*np.exp(-x/t)
q,_=curve_fit(fB,xb,yb,p0=[2.7,2,3]); print('B exp',q,np.sqrt(np.mean((fB(xb,*q)-yb)**2)))
def fB2(x,c,b,n): return c+b*x**(-n)
q2,_=curve_fit(fB2,xb,yb,p0=[2.7,2,1]); print('B pow',q2,np.sqrt(np.mean((fB2(xb,*q2)-yb)**2)))
