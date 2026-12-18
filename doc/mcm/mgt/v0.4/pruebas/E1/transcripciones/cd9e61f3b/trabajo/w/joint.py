import pandas as pd,numpy as np
from scipy.optimize import least_squares
d='/tmp/e1/cd9e61f3b/'
A=pd.read_csv(d+'fuente_A.csv');B=pd.read_csv(d+'fuente_B.csv')
L=np.r_[A.L.values,B.L.values]*1.0;y=np.r_[A.y.values,B.y.values]
Z=np.arange(30,151,10)*1.0
def f(p,L,n):
    la,al,be,llc=p
    return la+al*np.log(L)-np.logaddexp(0,n*(al-be)*(np.log(L)-llc))/n
def res(p,n): return np.log(y)-f(p,L,n)
for n in [0.5,1,1.5,2,3,4,6,10,30]:
    best=None
    for llc in np.linspace(2,7,11):
        s=least_squares(res,[0.94,1.7,1.0,llc],args=(n,))
        if best is None or s.cost<best.cost: best=s
    s=best
    chi=np.sum((s.fun/0.005)**2)
    print(n,np.round(s.x,3),'Lc=%.1f'%np.exp(s.x[3]),'chi2=%.1f'%chi,np.round(np.exp(f(s.x,Z,n)),0))
