import numpy as np, pandas as pd
from scipy.optimize import curve_fit, least_squares
A=pd.read_csv('instrumento_A.csv'); B=pd.read_csv('instrumento_B.csv')
xa,ya=A.x.values,A.lectura.values; xb,yb=B.x.values,B.lectura.values
f=lambda x,a,b,c: a*x**b+c
p,cv=curve_fit(f,xa,ya,p0=[3,0.5,0]); print('A fit',p,np.sqrt(np.diag(cv)),'res sd',np.std(ya-f(xa,*p)))
# B pure power law
g=lambda x,a,b: a*x**b
q,cq=curve_fit(g,xb,yb,p0=[3,0.6]); print('B pow',q,np.sqrt(np.diag(cq)),'res sd',np.std(yb-g(xb,*q)))
g2=lambda x,a,b,c: a*x**b+c
q2,_=curve_fit(g2,xb,yb,p0=[3,0.6,0]); print('B pow+c',q2)
