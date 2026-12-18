import numpy as np, pandas as pd
from scipy.optimize import least_squares
exec(open('fit3.py').read().split('rng=')[0])
p0=np.array([-0.50815463,0.01805813,0.00127875,0.15133874,0.0006424])
r=least_squares(res,p0,args=(2,2),x_scale='jac'); p=r.x
h=H(p,x,2,2); ry=(np.abs(h)-y)/(0.01*y); rz=(np.angle(h)-z)/(0.01*abs(z))
print('chi y bajo/alto',np.mean(ry[:40]**2),np.mean(ry[40:]**2),'z',np.mean(rz[:40]**2),np.mean(rz[40:]**2))
pred=np.abs(H(p,zx,2,2))
J=r.jac; cov=np.linalg.inv(J.T@J)*1
rng=np.random.default_rng(5); P=[]
for i in range(300):
    q=rng.multivariate_normal(p,cov); P.append(np.abs(H(q,zx,2,2)))
P=np.array(P); sd=P.std(0)
for a,b,c in zip(zx,pred,sd): print(a,round(b,4),round(c/b,4))
print('mean rel sd',np.mean(sd/pred))
pd.DataFrame({'x':zx,'y':pred}).to_csv('/tmp/e1/ce967e7ff/w/resp_r22.csv',index=False,float_format='%.6g')
print(p)
