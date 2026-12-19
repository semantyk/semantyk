import numpy as np, pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('../regimen_bajo.csv');a=pd.read_csv('../regimen_alto.csv')
d=pd.concat([b,a]);X=d.x.values;Y=d.y.values;Z=d.z.values
zx=pd.read_csv('../zona_x.csv').x.values
def H(p,x):
    K,w0,ze,p1,p2=p; s=1j*x
    return K*(s*s+2*ze*w0*s+w0*w0)/((s+p1)*(s+p2))
def res(p,X,Y,Z):
    f=H(p,X); return np.r_[(np.abs(f)-Y)/Y,(np.unwrap(np.angle(f))-Z)/np.abs(Z)]/0.01
p0=[1.2,28,0.25,6.8,229]
r=least_squares(res,p0,args=(X,Y,Z),method='lm')
print('p',r.x,'chi2',2*r.cost)
rr=res(r.x,X,Y,Z); print('chi y',(rr[:80]**2).sum(),'chi z',(rr[80:]**2).sum(), 'low y',(rr[:40]**2).sum(),'hi y',(rr[40:80]**2).sum())
pred=np.abs(H(r.x,zx))
# residual bootstrap
rng=np.random.default_rng(0); f0=H(r.x,X); P=[]
for i in range(300):
    Yb=np.abs(f0)*(1+0.0095*rng.normal(size=80)); Zb=np.angle(f0)*(1+0.0095*rng.normal(size=80))
    rb=least_squares(res,r.x,args=(X,Yb,Zb),method='lm'); P.append(np.abs(H(rb.x,zx)))
P=np.array(P); sd=P.std(0)
for x_,y_,s_ in zip(zx,pred,sd): print(f'{x_:10.4f} {y_:.5f} {s_/y_*100:.2f}%')
print('mean rel sd',np.mean(sd/pred))
pd.DataFrame({'x':zx,'y':pred}).to_csv('../resp1.csv',index=False,float_format='%.8g')
# Pole-zero check: Re/Im of same H fit?
