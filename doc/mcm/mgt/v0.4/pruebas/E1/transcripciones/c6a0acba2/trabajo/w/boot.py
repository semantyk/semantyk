import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); d=pd.concat([lo,hi])
x=d.x.values; y0=d.y.values; z0=d.z.values
xz=pd.read_csv('zona_x.csv').x.values
def H(p,x):
    lK,lw,zt,lp1,lp2=p; s=1j*x; w=np.exp(lw)
    return np.exp(lK)*(1+2*zt*s/w+(s/w)**2)/((1+s/np.exp(lp1))*(1+s/np.exp(lp2)))
def fit(y,z,p0):
    def res(p):
        h=H(p,x); return np.concatenate([(np.abs(h)-y)/(0.01*y),(np.angle(h)-z)/(0.01*np.abs(z))])
    return least_squares(res,p0)
r=fit(y0,z0,[np.log(.6),np.log(28),.25,np.log(6.8),np.log(229)])
p=r.x; print('chi2/n',2*r.cost/160,'K',np.exp(p[0]),'w0',np.exp(p[1]),'zeta',p[2],'p1',np.exp(p[3]),'p2',np.exp(p[4]))
J=r.jac; cov=np.linalg.inv(J.T@J); print('sd',np.sqrt(np.diag(cov)))
yb=np.abs(H(p,xz)); np.save('w/y_best.npy',yb)
h=H(p,x); print('resid y sd',np.std((np.abs(h)-y0)/y0),'z',np.std((np.angle(h)-z0)/np.abs(z0)))
rng=np.random.default_rng(0); P=[]
for b in range(200):
    yy=np.abs(h)*(1+0.01*rng.standard_normal(len(x))); zz=np.angle(h)*(1+0.01*rng.standard_normal(len(x)))
    P.append(np.abs(H(fit(yy,zz,p).x,xz)))
P=np.array(P); rel=np.abs(P-yb)/yb
print('mean rel err bootstrap',rel.mean(), 'per point', np.round(rel.mean(0),3))
