import numpy as np,pandas as pd
from scipy.optimize import least_squares
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv')
def fitc(x,r,name):
  # r = c0 + c1 x^p
  best=None
  for p0 in [-2,-1,-0.5,0.5,1,2]:
    f=lambda t: (t[0]+t[1]*x**t[2])/r-1
    s=least_squares(f,[r.mean(),0.1,p0])
    if best is None or s.cost<best.cost: best=s
  J=best.jac; cov=np.linalg.inv(J.T@J)*(2*best.cost/(len(x)-3))
  print(name,best.x,np.sqrt(np.diag(cov)),'rms',np.sqrt(2*best.cost/len(x)))
fitc(L.x.values,L.y.values/L.x.values,'lento y/x=a+d x^q')
fitc(R.x.values,R.y.values/R.x.values**2,'rapido y/x2=b+c x^p')
