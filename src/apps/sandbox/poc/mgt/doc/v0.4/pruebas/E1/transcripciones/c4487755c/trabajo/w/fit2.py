import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c4487755c/fuente_A.csv');B=pd.read_csv('/tmp/e1/c4487755c/fuente_B.csv')
La,ya=A.L.values*1.0,A.y.values;Lb,yb=B.L.values*1.0,B.y.values
Lx=np.arange(30,151,10)*1.0
for deg in (1,2):
  p=np.polyfit(Lb,yb,deg); print('B poly',deg,p,np.std(yb/np.polyval(p,Lb)-1))
def frc(p,L):
  b2,a=p; return b2*(L*(1+a)/(1-a)-2*a*(1-a**L)/(1-a)**2)
def wlc(p,L):
  c,P=p; return c*(2*P*L-2*P*P*(1-np.exp(-L/P)))
def wlc_off(p,L):
  c,P,L0=p; L=L+L0; return c*(2*P*L-2*P*P*(1-np.exp(-L/P)))
for name,f,p0 in [('frc',frc,[2.4,0.9]),('wlc',wlc,[1,22]),('wlc_off',wlc_off,[1,22,0])]:
  for bs in (False,True):
    def r(p):
      q=p[:-1] if bs else p; s=p[-1] if bs else 1
      return np.r_[np.log(f(q,La)/ya),np.log(s*f(q,Lb)/yb)]
    res=least_squares(r,list(p0)+([1] if bs else []))
    rr=r(res.x); q=res.x[:-1] if bs else res.x
    print(name,bs,np.round(res.x,4),'A %.4f B %.4f'%(np.std(rr[:13]),np.std(rr[13:])),'meanA %.4f'%rr[:13].mean())
    print('  resA',np.round(rr[:13]*100,2))
    print('  ',np.round(f(q,Lx),1))
