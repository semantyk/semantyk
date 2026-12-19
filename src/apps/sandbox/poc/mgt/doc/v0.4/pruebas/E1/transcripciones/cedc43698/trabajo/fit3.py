import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
la,ya=A.L.values.astype(float),A.y.values;lb,yb=B.L.values.astype(float),B.y.values
Z=np.arange(30,151,10.)
def model(L,a,al,xi,n,be):
    return a*L**al*(1+(L/xi)**n)**((be-al)/n)
def fit(kfree,befree,n0=0.4):
    def unpack(p):
        a,al,xi,n=np.exp(p[0]),p[1],np.exp(p[2]),np.exp(p[3]);i=4
        k=np.exp(p[i]) if kfree else 1.0; i+=kfree
        be=p[i] if befree else 1.0
        return a,al,xi,n,k,be
    def res(p):
        a,al,xi,n,k,be=unpack(p)
        return np.r_[np.log(ya/model(la,a,al,xi,n,be))/0.005,np.log(yb/(k*model(lb,a,al,xi,n,be)))/0.005]
    p0=[1,1.7,np.log(60),n0]+([0] if kfree else [])+([1.0] if befree else [])
    r=least_squares(res,p0);rr=r.fun
    a,al,xi,n,k,be=unpack(r.x)
    print(f'kfree={kfree} befree={befree} chiA={np.sum(rr[:13]**2):.1f} chiB={np.sum(rr[13:]**2):.1f} al={al:.3f} xi={xi:.1f} n={n:.2f} k={k:.3f} be={be:.3f}')
    print(np.round(model(Z,a,al,xi,n,be)))
for kf in (0,1):
  for bf in (0,1):
    for n0 in (-1,0.4,1.5): fit(kf,bf,n0)
# pure power B chi
x=np.log(lb);p=np.polyfit(x,np.log(yb),1);print('B pure chi',np.sum(((np.log(yb)-np.polyval(p,x))/0.005)**2))
x=np.log(la);p=np.polyfit(x,np.log(ya),1);print('A pure chi',np.sum(((np.log(ya)-np.polyval(p,x))/0.005)**2), p)
print('A pure pred',np.round(np.exp(np.polyval(p,np.log(Z)))))
