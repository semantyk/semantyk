import numpy as np, pandas as pd
from scipy.optimize import curve_fit
h=pd.read_csv('../regimen_alto.csv'); l=pd.read_csv('../regimen_bajo.csv')
x,y,z=h.x.values,h.y.values,h.z.values
for p in [1,1.5,2,3]:
    f=lambda x,A,B: A/x+B/x**(p)
    po,pc=curve_fit(f,x,z,p0=[220,1],sigma=0.01*z)
    r=(f(x,*po)-z)/(0.01*z); print('z hi p',p,po,'chi2',(r**2).sum())
for p in [0.5,1,1.5,2,3]:
    f=lambda x,A,B: A+B/x**p
    po,pc=curve_fit(f,x,y,p0=[1.2,-1],sigma=0.01*y)
    r=(f(x,*po)-y)/(0.01*y); print('y hi p',p,po,'chi2',(r**2).sum())
x,y,z=l.x.values,l.y.values,l.z.values
for p in [1.5,2,3]:
    f=lambda x,A,B: A*x+B*x**p
    po,pc=curve_fit(f,x,z,p0=[-0.13,0],sigma=0.01*np.abs(z))
    r=(f(x,*po)-z)/(0.01*z); print('z lo p',p,po,'chi2',(r**2).sum())
for p in [1,1.5,2,3]:
    f=lambda x,A,B: A+B*x**p
    po,pc=curve_fit(f,x,y,p0=[0.6,0],sigma=0.01*y)
    r=(f(x,*po)-y)/(0.01*y); print('y lo p',p,po,'chi2',(r**2).sum())
