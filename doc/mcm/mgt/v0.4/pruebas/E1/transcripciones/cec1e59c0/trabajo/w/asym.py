import numpy as np, pandas as pd
from scipy.optimize import curve_fit
b=pd.read_csv('../regimen_bajo.csv');a=pd.read_csv('../regimen_alto.csv')
x=a.x.values; zx=a.z.values*x; y=a.y.values
for p in [1,1.5,2,3]:
    f=lambda x,A,B: A*(1+B/x**p)
    po,pc=curve_fit(f,x,zx,p0=[224,-1e3],sigma=0.01*zx); r=(f(x,*po)-zx)/(0.01*zx)
    print('zx p',p,po,(r**2).sum())
for p in [1,2,3]:
    f=lambda x,A,B: A*(1+B/x**p)
    po,pc=curve_fit(f,x,y,p0=[1.2,-1e3],sigma=0.01*y); r=(f(x,*po)-y)/(0.01*y)
    print('y p',p,po,(r**2).sum())
x=b.x.values; zx=b.z.values/x; y=b.y.values
for p in [1,2,3]:
    f=lambda x,A,B: A*(1+B*x**p)
    po,pc=curve_fit(f,x,zx,p0=[-.13,-1e-3],sigma=0.01*np.abs(zx)); r=(f(x,*po)-zx)/(0.01*zx)
    print('low z/x p',p,po,(r**2).sum())
    po,pc=curve_fit(f,x,y,p0=[.6,-1e-3],sigma=0.01*y); r=(f(x,*po)-y)/(0.01*y)
    print('low y p',p,po,(r**2).sum())
