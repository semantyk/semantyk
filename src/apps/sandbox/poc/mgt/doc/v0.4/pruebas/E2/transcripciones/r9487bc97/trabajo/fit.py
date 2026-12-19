import numpy as np, pandas as pd
from scipy.optimize import brentq, least_squares
from scipy.integrate import solve_ivp
d=pd.read_csv('temprana.csv'); N=164149; Z=114175/N
R0=-np.log(1-Z)/Z; print('R0',R0)
t=d.t.values; y=d.activos.values; n=d.nuevos.values
for a,b in [(1,72),(30,72),(45,72)]:
  m=(t>=a)&(t<=b)
  print(a,b,'r_y',np.polyfit(t[m],np.log(y[m]),1)[0],'r_n',np.polyfit(t[m],np.log(n[m]),1)[0], 'y/n',y[m].sum()/n[m].sum())
