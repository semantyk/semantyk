import numpy as np, pandas as pd
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
for D in (A,B):
  L=D.L.values*1.;y=D.y.values
  s=np.diff(np.log(y))/np.diff(np.log(L))
  print(np.round(s,3))
  print('y/L',np.round(y/L,3))
from numpy.polynomial import polynomial as P
L=A.L.values*1.;y=A.y.values
for deg in (1,2,3):
  c=np.polyfit(L,y,deg); r=(np.polyval(c,L)-y)/y
  print(deg,c,np.sqrt(np.mean(r**2)))
