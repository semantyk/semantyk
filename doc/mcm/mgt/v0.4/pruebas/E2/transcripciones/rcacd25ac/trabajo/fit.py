import numpy as np, pandas as pd
from scipy.optimize import curve_fit
A=pd.read_csv('instrumento_A.csv'); B=pd.read_csv('instrumento_B.csv')
xa,ra=A.x.values,A.lectura.values; xb,rb=B.x.values,B.lectura.values
f=lambda x,c,b,be: c+b*x**be
p,cov=curve_fit(f,xa,ra,p0=[0,4,0.6]); print('A fit c,b,beta',p,np.sqrt(np.diag(cov)))
res=ra-f(xa,*p); print('A resid sd',res.std(), 'rel to y1?')
# B pure power
g=lambda x,a,be: a*x**be
q,cq=curve_fit(g,xb,rb,p0=[4,0.6]); print('B pure power',q,np.sqrt(np.diag(cq)), (rb-g(xb,*q)).std())
# B log-log local slope
lx,ly=np.log(xb),np.log(rb)
for i in range(0,36,7): 
    s=slice(i,min(i+8,36)); print(xb[s][0], np.polyfit(lx[s],ly[s],1)[0])
