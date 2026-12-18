import pandas as pd, numpy as np
from scipy.optimize import least_squares
l=pd.read_csv('lento.csv');r=pd.read_csv('rapido.csv');z=pd.read_csv('zona_x.csv')
X=np.r_[l.x,r.x];Y=np.r_[l.y,r.y]
models={
 'sum':(lambda p,x: p[0]*x+p[1]*x**2,[0.19,0.38]),
 'crossn':(lambda p,x: p[0]*x*(1+(x/p[1])**p[2])**(1/p[2]),[0.19,0.5,1.0]),
 'abc15':(lambda p,x: p[0]*x+p[1]*x**2+p[2]*x**1.5,[0.19,0.38,0.5]),
 'abcpow':(lambda p,x: p[0]*x+p[1]*x**2+p[2]*x**p[3],[0.19,0.38,0.5,1.5]),
 'crossn_q':(lambda p,x: p[0]*x*(1+(x/p[1])**p[2])**(1/p[2])*(1+p[3]*x/(1+x)),[0.19,0.5,1.0,0.]),
}
res={}
for k,(f,p0) in models.items():
    fn=lambda p: np.log(f(p,X))-np.log(Y)
    s=least_squares(fn,p0,max_nfev=20000)
    chi=np.sum(s.fun**2)/1e-4
    print(k,s.x,'chi2',round(chi,1),'dof',24-len(p0))
    res[k]=(f,s.x)
for k,(f,p) in res.items():
    print(k,np.round(f(p,z.x.values),4))
