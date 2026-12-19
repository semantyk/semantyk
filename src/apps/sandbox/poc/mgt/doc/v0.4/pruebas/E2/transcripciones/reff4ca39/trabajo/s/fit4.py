import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv("conjunto_A.csv");B=pd.read_csv("conjunto_B.csv")
fA=lambda x,z: 1.9503*x**1.684*np.exp(0.0415*z)
fB=lambda x,z: 17.5635*x+2.2395*z-68.4929
print("A model on B rel resid mean/sd",np.mean(B.y/fA(B.x,B.z)-1),np.std(B.y/fA(B.x,B.z)-1))
print("B model on A",np.mean(A.y/fB(A.x,A.z)-1),np.std(A.y/fB(A.x,A.z)-1))
# B linear with extra terms, relative weights
x,z,y=B.x.values,B.z.values,B.y.values
M=np.c_[np.ones_like(x),x,z,x*x,z*z,x*z]/y[:,None]
c=np.linalg.lstsq(M,np.ones_like(y),rcond=None)[0];print("B quad",c, np.std(M@c-1))
M=np.c_[np.ones_like(x),x,z]/y[:,None]
c=np.linalg.lstsq(M,np.ones_like(y),rcond=None)[0];print("B lin",c, np.std(M@c-1))
# A: check residual structure vs z and x
x,z,y=A.x.values,A.z.values,A.y.values
r=np.log(y/fA(x,z))
for v,nm in ((x,'x'),(z,'z')):
    o=np.argsort(v); print(nm,np.round([r[o][i:i+12].mean() for i in range(0,60,12)],4))
# A with log y = a + p log x + k z + k2 z^2
M=np.c_[np.ones_like(x),np.log(x),z,z*z]
c=np.linalg.lstsq(M,np.log(y),rcond=None)[0];print("A z2",c,np.std(np.log(y)-M@c))
M=np.c_[np.ones_like(x),np.log(x),z,np.log(x)**2,np.log(x)*z]
c=np.linalg.lstsq(M,np.log(y),rcond=None)[0];print("A ext",c,np.std(np.log(y)-M@c))
