import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c4487755c/fuente_A.csv');B=pd.read_csv('/tmp/e1/c4487755c/fuente_B.csv')
La,ya=A.L.values*1.0,A.y.values;Lb,yb=B.L.values*1.0,B.y.values
Lx=np.arange(30,151,10)*1.0
print('B linear',np.polyfit(Lb,yb,1))
print('A quad',np.polyfit(La,ya,2), 'resid',np.std(ya/np.polyval(np.polyfit(La,ya,2),La)-1))
models={
 'pow_cross': (lambda p,L: np.exp(p[0])*L**p[1]/(1+(L/np.exp(p[2]))**(p[1]-1))**1, [0.8,1.7,4]),
 'pow_cross_n': (lambda p,L: np.exp(p[0])*L**p[1]/(1+(L/np.exp(p[2]))**(p[3]*(p[1]-1)))**(1/p[3]), [0.8,1.7,4,1]),
 'L2_rat': (lambda p,L: p[0]*L**2/(1+L/p[1])+p[2]*L, [2,20,0]),
 'exp_sat': (lambda p,L: p[0]*L*(1-np.exp(-L/p[1]))+p[2]*L, [44,30,0]),
 'tanh': (lambda p,L: p[0]*L*np.tanh(L/p[1])+p[2]*L, [44,30,0]),
}
def fitm(f,p0,Bscale=False):
    def r(p):
        q=p[:-1] if Bscale else p
        s=p[-1] if Bscale else 1.0
        return np.r_[np.log(f(q,La)/ya), np.log(s*f(q,Lb)/yb)]
    p0=list(p0)+([1.0] if Bscale else [])
    res=least_squares(r,p0,max_nfev=20000)
    q=res.x[:-1] if Bscale else res.x
    ra=r(res.x)
    return res.x, np.std(ra[:13]),np.std(ra[13:]), f(q,Lx)
for k,(f,p0) in models.items():
  for bs in (False,True):
    try:
      x,sa,sb,px=fitm(f,p0,bs)
      print(k,bs,np.round(x,4),'rmsA %.4f rmsB %.4f'%(sa,sb)); print('  ',np.round(px,1))
    except Exception as e: print(k,e)
