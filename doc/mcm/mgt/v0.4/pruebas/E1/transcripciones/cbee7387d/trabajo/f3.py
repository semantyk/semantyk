import numpy as np, pandas as pd
from scipy.optimize import curve_fit
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
def wlc(L,c,P): return c*(2*P*L-2*P**2*(1-np.exp(-L/P)))
def prw(L,c,g): return c*(L*(1+g)/(1-g)-2*g*(1-g**L)/(1-g)**2)
def pw(L,a,b): return a*L**b
for name,m,p0 in [('wlc',wlc,[1,10]),('prw',prw,[1,0.9]),('pw',pw,[2,1.7])]:
  for fs in 'AB':
    L,y=(LA,yA) if fs=='A' else (LB,yB)
    p,c=curve_fit(m,L,y,p0=p0,sigma=y,maxfev=200000)
    r=(m(L,*p)-y)/y
    print(name,fs,p,np.sqrt(np.diag(c)),'rms',round(np.sqrt(np.mean(r**2)),5),'resid%',np.round(r*100,2))
    if fs=='A': print('   B/pred',np.round(yB/m(LB,*p),3))
