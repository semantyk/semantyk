import numpy as np, pandas as pd
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('../regimen_bajo.csv'),pd.read_csv('../regimen_alto.csv')])
x,y,z=d.x.values,d.y.values,d.z.values
zx=pd.read_csv('../zona_x.csv').x.values
def H(p,xx):
    Ki,w,ze,a,b=p; s=1j*xx
    return Ki*(s*s+2*ze*w*s+w*w)/((s+a)*(s+b))
def res(p):
    f=H(p,x); return np.r_[(np.abs(f)-y)/(0.01*y),(np.angle(f)-z)/(0.01*np.abs(z))]
r=least_squares(res,[1.2,28,0.25,7,229],method='lm')
p=r.x; J=r.jac; cov=np.linalg.inv(J.T@J)
print('chi2',2*r.cost,'p',p,'sd',np.sqrt(np.diag(cov)))
print('K0',p[0]*p[1]**2/(p[3]*p[4]))
yp=np.abs(H(p,zx))
S=np.random.default_rng(0).multivariate_normal(p,cov,4000)
Y=np.array([np.abs(H(q,zx)) for q in S])
rel=Y.std(0)/yp
for xi,a,b in zip(zx,yp,rel): print(f'{xi:9.3f} {a:.5f} {b:.4f}')
print('mean rel sd',rel.mean())
# residual sanity
f=H(p,x); print('rms y',np.std((np.abs(f)-y)/y),'rms z',np.std((np.angle(f)-z)/np.abs(z)))
np.save('p.npy',p)
