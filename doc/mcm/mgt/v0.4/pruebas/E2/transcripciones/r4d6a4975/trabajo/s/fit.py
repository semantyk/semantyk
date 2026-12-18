import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('instrumento_A.csv');B=pd.read_csv('instrumento_B.csv');Z=pd.read_csv('zona_x.csv')
xa,la=A.x.values,A.lectura.values; xb,lb=B.x.values,B.lectura.values
# A alone
r=lambda p: p[0]+p[1]*xa**p[2]-la
s=least_squares(r,[1,3,0.6]); J=s.jac; cov=np.linalg.inv(J.T@J)*np.sum(s.fun**2)/(len(xa)-3)
print('A alone c,k,beta',s.x,np.sqrt(np.diag(cov)),'rms',np.std(s.fun))
# B alone pure power
r=lambda p: p[0]*xb**p[1]-lb
s2=least_squares(r,[3,0.8]);print('B pure power',s2.x,'rms',np.std(s2.fun))
r=lambda p: p[0]+p[1]*xb**p[2]-lb
s3=least_squares(r,[0,3,0.8]);print('B offset power',s3.x,'rms',np.std(s3.fun))
