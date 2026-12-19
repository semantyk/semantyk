import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('../regimen_bajo.csv'); hi=pd.read_csv('../regimen_alto.csv'); zx=pd.read_csv('../zona_x.csv').x.values
d=pd.concat([lo,hi]); x=d.x.values; y0=d.y.values; z0=d.z.values
p=np.load('fit_mp_0_0_1_2_0.npy')
def F(p,w):
    s=1j*w; t=10**p[1]; zt=p[2]
    return p[0]*(1+2*zt*t*s+(t*s)**2)/(1+s*10**p[3])/(1+s*10**p[4])
def res(p,y,z):
    f=F(p,x); return np.r_[(np.abs(f)-y)/(0.01*y),(np.unwrap(np.angle(f))-z)/(0.01*np.abs(z))]
r=least_squares(res,p,args=(y0,z0)); J=r.jac; cov=np.linalg.inv(J.T@J)
print(r.x, np.sqrt(np.diag(cov)))
fb=F(r.x,x); 
rng=np.random.default_rng(0); P=[]
for b in range(200):
    y=np.abs(fb)*(1+0.01*rng.normal(size=80)); z=np.angle(fb)*(1+0.01*rng.normal(size=80))
    rb=least_squares(res,r.x,args=(y,z)); P.append(np.abs(F(rb.x,zx)))
P=np.array(P); m=np.abs(F(r.x,zx))
print(np.round(m,4)); print(np.round(P.std(0)/m,3))
pd.DataFrame({'x':zx,'y':m}).to_csv('../resp_mp.csv',index=False)
# residual check per region
f=F(r.x,x)
print('y resid lo/hi',np.std((np.abs(f)-y0)/y0*100)); print('z resid', np.std((np.angle(f)-z0)/np.abs(z0)*100))
