import numpy as np,pandas as pd,json
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
a=pd.read_csv('experimento1.csv');b=pd.read_csv('experimento2.csv');t=a.t.values
ic=json.load(open('condiciones_iniciales.json'))
x1=a.x.values;v2=b.v.values
import sys
deg=int(sys.argv[1]); vterms=len(sys.argv)>2
def g(c,x,v):
    s=sum(c[i]*x**(i) for i in range(deg+1))
    if vterms: s=s+c[deg+1]*v**2+c[deg+2]*x*v**2
    return s
def sim(c,x0,v0,tt):
    r=solve_ivp(lambda _,y:[y[1],g(c,y[0],y[1])],(0,tt[-1]),[x0,v0],t_eval=tt,rtol=1e-9,atol=1e-11,method='DOP853')
    if r.y.shape[1]!=len(tt): return np.full((2,len(tt)),1e3)
    return r.y
def res(p):
    nc=deg+1+(2 if vterms else 0);c=p[:nc];x0,v0=p[nc:nc+2]
    y1=sim(c,ic['experimento1']['x0'],ic['experimento1']['v0'],t)
    y2=sim(c,x0,v0,t)
    return np.concatenate([(y1[0]-x1)/0.009,(y2[1]-v2)/0.024])
c0=[0,-1.146,-1.325,-0.578]+[0]*(deg-3)+([0,0] if vterms else [])
p0=np.array(c0+[-0.93,v2[0]])
r=least_squares(res,p0,x_scale='jac')
print('cost chi2',2*r.cost,'n',len(r.fun));print(r.x.round(4))
J=r.jac;cov=np.linalg.inv(J.T@J)*(2*r.cost/(len(r.fun)-len(r.x)));print('sd',np.sqrt(np.diag(cov)).round(4))
np.save(f'fit_{deg}_{int(vterms)}.npy',r.x);np.save(f'cov_{deg}_{int(vterms)}.npy',cov)
