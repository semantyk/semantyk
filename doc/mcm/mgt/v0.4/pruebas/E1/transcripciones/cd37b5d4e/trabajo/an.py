import numpy as np, pandas as pd
from scipy.optimize import curve_fit
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
for name,D in [('A',A),('B',B)]:
    L=D.L.values.astype(float);y=D.y.values
    p=np.polyfit(np.log(L),np.log(y),1);print(name,'powerlaw',p)
    p2=np.polyfit(np.log(L),np.log(y),2);print(name,'quad loglog',p2)
    # local slopes
    s=np.diff(np.log(y))/np.diff(np.log(L));print(name,'local slopes',np.round(s,3))
    print(name,'y/L',np.round(y/L,3))
    print(name,'y/(L lnL)',np.round(y/(L*np.log(L)),3))
    print(name,'y/L^2',np.round(y/L**2,4))
