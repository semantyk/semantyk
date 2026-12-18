import numpy as np, pandas as pd
from scipy.optimize import curve_fit
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
def g1(L,a,al,xi): return a*L**al/(1+L/xi)**(al-1)
def g2(L,a,al,xi,p): return a*L**al/(1+(L/xi)**p)**((al-1)/p)
for name,m,p0 in [('g1',g1,[2,1.8,50]),('g2',g2,[2,1.8,50,1])]:
  for fitset in ['A','B']:
    L,y=(LA,yA) if fitset=='A' else (LB,yB)
    try:
        p,c=curve_fit(m,L,y,p0=p0,sigma=y,maxfev=200000)
        r=(m(L,*p)-y)/y
        print(name,fitset,p,np.sqrt(np.diag(c)),'rms',np.sqrt(np.mean(r**2)))
        if fitset=='A':
            q=yB/m(LB,*p); print('  B/pred',np.round(q,3))
    except Exception as e: print(name,fitset,e)
# B: linear + intercept residuals vs power
for name,f in [('lin',lambda L,a,b:a*L+b),('pow',lambda L,a,b:a*L**b)]:
    p,_=curve_fit(f,LB,yB,p0=[45,1] if name=='pow' else [45,-800],sigma=yB)
    r=(f(LB,*p)-yB)/yB; print(name,p,'rms',np.sqrt(np.mean(r**2)), np.round(r*100,2))
