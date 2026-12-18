import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); d=pd.concat([lo,hi])
x=d.x.values; y=d.y.values; z=d.z.values
xz=pd.read_csv('zona_x.csv').x.values
def biq(p,x):
    s=1j*x; n0,n1,n2,d1,d2=p
    return (n0+n1*s+n2*s*s)/(1+d1*s+d2*s*s)
def res(p,f):
    h=f(p,x); return np.concatenate([(h.real-y)/(0.01*y),(h.imag-z)/(0.01*np.abs(z))])
best=None
rng=np.random.default_rng(0)
for k in range(300):
    p0=[0.6,rng.normal(0,1)*10**rng.uniform(-3,0),1.2*10**rng.uniform(-5,-2),10**rng.uniform(-3,0),10**rng.uniform(-5,-2)]
    p0[2]=1.2*p0[4]
    r=least_squares(lambda p:res(p,biq),p0,x_scale='jac',max_nfev=2000)
    if best is None or r.cost<best.cost: best=r
p=best.x; print('biq chi2/n',2*best.cost/160,p)
print('poles disc', p[3]**2-4*p[4])
yb=biq(p,xz).real
np.save('w/y_biq.npy',yb)
# two-pole
def tp(p,x):
    c,b1,l1,b2,l2=p; s=1j*x
    return c+b1/(1+s*np.exp(l1))+b2/(1+s*np.exp(l2))
r=least_squares(lambda p:res(p,tp),[1.18774335,-3.3821908,-4.35780097,2.80035082,-2.76632335])
print('tp',2*r.cost/160,r.x)
yt=tp(r.x,xz).real
for a,b,c in zip(xz,yb,yt): print(f"{a:10.3f} {b:.5f} {c:.5f} {abs(b-c)/c:.4f}")
