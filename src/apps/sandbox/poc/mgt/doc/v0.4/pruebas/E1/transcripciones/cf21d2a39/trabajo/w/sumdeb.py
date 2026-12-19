import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); d=pd.concat([lo,hi])
x=d.x.values;y=d.y.values;z=d.z.values
zx=pd.read_csv('zona_x.csv').x.values
def f(p,x):
    c,a1,l1,a2,l2=p; s=1j*x
    return c+a1/(1+s*np.exp(l1))+a2/(1+s*np.exp(l2))
def lp(F):
    return np.log(np.abs(F)), np.unwrap(np.angle(F))
def res(p,xx=x):
    # use dense grid to unwrap phase continuously
    g=np.sort(np.r_[np.logspace(-3,6,3000),xx]); Fg=f(p,g); ph=np.unwrap(np.angle(Fg))
    phx=np.interp(np.log(xx),np.log(g),ph)
    return np.r_[(np.log(np.abs(f(p,xx)))-np.log(y))/0.01,(phx-z)/(0.01*np.abs(z))]
r=least_squares(res,[1.2,0.58,np.log(0.147),-1.18,np.log(0.00437)])
print(r.x,np.exp(r.x[[2,4]]),2*r.cost/160)
fix=lambda q:[1.2,0.6,q[0],-1.2,q[1]]
r2=least_squares(lambda q:res(fix(q)),[np.log(0.147),np.log(0.00437)])
print('fixed amps',np.exp(r2.x),2*r2.cost/160)
print(np.round(np.abs(f(r.x,zx)),4))
print(np.round(np.abs(f(fix(r2.x),zx)),4))
