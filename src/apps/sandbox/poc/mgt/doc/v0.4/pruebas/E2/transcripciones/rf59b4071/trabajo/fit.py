import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('instrumento_A.csv');B=pd.read_csv('instrumento_B.csv')
xa,ra=A.x.values,A.lectura.values; xb,rb=B.x.values,B.lectura.values
# A alone
def fa(p): a,b,c=p; return a*xa**b+c-ra
s=least_squares(fa,[3,.5,0]); print('A alone',s.x, np.std(s.fun))
J=s.jac; cov=np.linalg.inv(J.T@J)*np.var(s.fun)*30/27; print('sd',np.sqrt(np.diag(cov)))
# B alone power law
def fb(p): a,b=p; return a*xb**b-rb
s2=least_squares(fb,[3,.5]); print('B pure power',s2.x,np.std(s2.fun/rb))
