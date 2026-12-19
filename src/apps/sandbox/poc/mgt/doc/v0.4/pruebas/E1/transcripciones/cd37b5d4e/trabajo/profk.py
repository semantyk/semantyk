import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA=A.L.values.astype(float);yA=A.y.values;LB=B.L.values.astype(float);yB=B.y.values
L=np.r_[LA,LB];y=np.r_[yA,yB]
X=np.arange(30,151,10.);sig=0.005
def f(p,L,k):
    a,b,lx=p; xi=np.exp(lx)
    return np.log(a)+b*np.log(L)-(b-1)/k*np.log1p((L/xi)**k)
for k in [0.5,0.74,1,1.25,1.48,1.75,2,2.5,3,4,6]:
    s=least_squares(lambda p:(f(p,L,k)-np.log(y))/sig,[2.5,1.7,4],bounds=([1e-3,1.0,0],[100,3,8]))
    print(k,round(2*s.cost,2),np.round(s.x,3),np.round(np.exp(f(s.x,X,k)),0)[[0,2,4,8,12]])
