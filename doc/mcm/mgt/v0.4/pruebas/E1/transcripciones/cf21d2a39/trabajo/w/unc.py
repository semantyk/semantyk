import numpy as np, pandas as pd
from scipy.optimize import least_squares
exec(open('w/fit4.py').read().split('best=None')[0].replace("nz=int(sys.argv[1]); npo=int(sys.argv[2]); ns=int(sys.argv[3])","nz=1;npo=1"))
p=np.load('w/p_q11mp.npy')
r=least_squares(res,p)
J=r.jac; C=np.linalg.inv(J.T@J)
print(r.x, np.sqrt(np.diag(C)))
rng=np.random.default_rng(0)
S=rng.multivariate_normal(r.x,C,2000)
Y=np.array([np.exp(F(s,zx)[0]) for s in S])
y0=np.exp(F(r.x,zx)[0])
print(np.round(y0,4)); print(np.round(Y.std(0)/y0,3))
# parametric bootstrap refits
B=[]
for b in range(100):
    lm,ph=F(r.x,x)
    yb=np.exp(lm)*(1+0.01*rng.standard_normal(len(x))); zb=ph*(1+0.01*rng.standard_normal(len(x)))
    def rb(q):
        a,c=F(q,x); return np.r_[(a-np.log(yb))/0.01,(c-zb)/(0.01*np.abs(zb))]
    rr=least_squares(rb,r.x)
    B.append(np.exp(F(rr.x,zx)[0]))
B=np.array(B); print('boot rel sd',np.round(B.std(0)/y0,3)); print('mean rel err',np.mean(np.abs(B-y0)/y0,1).mean())
