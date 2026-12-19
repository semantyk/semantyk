import numpy as np, pandas as pd
from scipy.optimize import curve_fit, least_squares
A=pd.read_csv('/tmp/e2/r44eea9fe/instrumento_A.csv'); B=pd.read_csv('/tmp/e2/r44eea9fe/instrumento_B.csv')
xa,ra=A.x.values,A.lectura.values; xb,rb=B.x.values,B.lectura.values
f=lambda x,a,b,c: a*x**b+c
p,cov=curve_fit(f,xa,ra,p0=[3,0.5,0])
print('A fit',p,np.sqrt(np.diag(cov)), 'resid sd',np.std(ra-f(xa,*p)))
# B alone power-law fit
g=lambda x,a,b: a*x**b
q,cq=curve_fit(g,xb,rb,p0=[3,.6]); print('B pow',q,np.sqrt(np.diag(cq)),np.std(rb/g(xb,*q)-1))
