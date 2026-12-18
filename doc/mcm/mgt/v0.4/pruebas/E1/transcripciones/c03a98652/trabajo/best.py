import numpy as np,sys
exec(open('rat.py').read().split("rng=np.random")[0].replace("mode=sys.argv[1]; zr,zc,pr,pc=map(int,sys.argv[2:6]); ntry=int(sys.argv[6])","mode='polar';zr,zc,pr,pc=0,1,0,1"))
from scipy.optimize import least_squares
rng=np.random.default_rng(1);best=None
for t in range(200):
    p0=np.r_[np.log(.6),rng.uniform(-1,8),rng.normal(0,1),rng.uniform(-1,8),rng.normal(0,1)]
    r=least_squares(res,p0,max_nfev=3000)
    if best is None or r.cost<best.cost: best=r
p=best.x;print(2*best.cost,p, 'K',np.exp(p[0]),'wz',np.exp(p[1]),'zz',p[2],'wp',np.exp(p[3]),'zp',p[4])
J=best.jac;cov=np.linalg.inv(J.T@J);print('se',np.sqrt(np.diag(cov)))
yp,zp=pred(p,zx);print(np.c_[zx,yp,zp])
np.save('best_polar.npy',p)
# band from cov
S=rng.multivariate_normal(p,cov,500);Y=np.array([pred(s,zx)[0] for s in S]);print('rel sd',(Y.std(0)/yp).round(3))
