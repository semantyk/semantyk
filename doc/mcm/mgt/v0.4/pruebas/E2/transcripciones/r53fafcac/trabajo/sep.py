import pandas as pd, numpy as np
from scipy.optimize import least_squares
l=pd.read_csv('lento.csv');r=pd.read_csv('rapido.csv')
for name,d,lead in [('lento',l,1),('rapido',r,2)]:
    x=d.x.values;y=d.y.values
    for corr in [None,'pow']:
        if corr is None:
            f=lambda p,x: p[0]*x**lead+p[1]*x**(3-lead); p0=[0.2,0.5]
        else:
            f=lambda p,x: p[0]*x**lead*(1+p[1]*x**p[2]); p0=[0.2,1,0.7 if lead==1 else -0.7]
        s=least_squares(lambda p: np.log(f(p,x))-np.log(y),p0,max_nfev=20000)
        print(name,corr,s.x,'chi2',round(np.sum(s.fun**2)/1e-4,1),'n',len(x)-len(p0))
