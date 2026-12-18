import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('instrumento_A.csv');B=pd.read_csv('instrumento_B.csv');Z=pd.read_csv('zona_x.csv')
xa,ra=A.x.values,A.lectura.values; xb,rb=B.x.values,B.lectura.values; xz=Z.x.values
for m in [0.5,1,1.5,2,3]:
  def res(p):
    G,c,al,be,k=p
    return np.r_[(G*al*xa**be+c-ra)/0.013,(al*xb**be*(1+k*(al*xb**be)**m)-rb)/(0.003*rb)]
  s=least_squares(res,[0.8,0.84,4.2,0.62,0.001],x_scale='jac'); p=s.x
  print(m,np.round(p,5),round(np.sum(s.fun**2),1),np.round(p[2]*xz[[0,5,6,11]]**p[3],3))
