import numpy as np, pandas as pd
from scipy.optimize import curve_fit
A=pd.read_csv('regimen_A.csv').values; B=pd.read_csv('regimen_B.csv').values
# fit A: a+b x + c sin(w x+p)
def fA(x,a,b,c,w,p,d): return a+b*x+(c+d*x)*np.sin(w*x+p)
pa,_=curve_fit(fA,A[:,0],A[:,1],p0=[2.3,0.2,0.7,2.8,0,0],maxfev=20000)
print(pa, np.std(A[:,1]-fA(A[:,0],*pa)))
def fB(x,a,b,k): return a+b*np.exp(-k*x)
pb,_=curve_fit(fB,B[:,0],B[:,1],p0=[2.7,2,0.3],maxfev=20000)
r=B[:,1]-fB(B[:,0],*pb); print(pb,np.std(r))
for x,y in A[A[:,0]>4]: print(x,y,fB(x,*pb))
def fB2(x,a,b,n): return a+b*x**(-n)
pb2,_=curve_fit(fB2,B[:,0],B[:,1],p0=[2.6,3,1],maxfev=20000); print(pb2,np.std(B[:,1]-fB2(B[:,0],*pb2)))
r=B[:,1]-fB(B[:,0],*pb)
X=np.c_[np.sin(2.70*B[:,0]),np.cos(2.70*B[:,0])]
c,*_=np.linalg.lstsq(X,r,rcond=None); print('osc amp in B',np.hypot(*c))
# overlap residual sigma
m=A[:,0]>4.05
print('A-Bfit in overlap (sigma units):',((A[m,1]-fB(A[m,0],*pb))/0.02).round(0))
