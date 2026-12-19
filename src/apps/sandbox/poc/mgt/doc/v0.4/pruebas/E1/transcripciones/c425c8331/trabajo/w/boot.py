import numpy as np, pandas as pd
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('/tmp/e1/c425c8331/regimen_bajo.csv'),pd.read_csv('/tmp/e1/c425c8331/regimen_alto.csv')])
x=d.x.values;y0=d.y.values;z0=d.z.values
xq=pd.read_csv('/tmp/e1/c425c8331/zona_x.csv').x.values
def m(p,x):
    s=1j*x;K,w,ze,p1,p2=np.exp(p)
    return K*(1+2*ze*s/w+(s/w)**2)/((1+s/p1)*(1+s/p2))
def res(p,y,z):
    g=m(p,x);return np.r_[(np.abs(g)-y)/y/0.01,(np.angle(g)-z)/np.abs(z)/0.01]
p_hat=np.log([0.6016,27.9645,0.2525,6.8042,228.7775])
r=least_squares(res,p_hat,args=(y0,z0));p_hat=r.x
print(np.exp(p_hat), 2*r.cost/155)
J=r.jac; cov=np.linalg.inv(J.T@J)*2*r.cost/155
print('rel sd params',np.sqrt(np.diag(cov)))
g=m(p_hat,x)
print('resid y',np.round((np.abs(g)-y0)/y0*100,2))
print('resid z',np.round((np.angle(g)-z0)/np.abs(z0)*100,2))
rng=np.random.default_rng(0);P=[]
gt=m(p_hat,x)
for b in range(200):
    yb=np.abs(gt)*(1+0.01*rng.standard_normal(80));zb=np.angle(gt)*(1+0.01*rng.standard_normal(80))
    rb=least_squares(res,p_hat,args=(yb,zb));P.append(np.abs(m(rb.x,xq)))
P=np.array(P);pr=np.abs(m(p_hat,xq))
for xi,a,s in zip(xq,pr,P.std(0)/pr): print(f'{xi:10.3f} {a:.5f} {100*s:.2f}%')
pd.DataFrame({'x':xq,'y':pr}).to_csv('/tmp/e1/c425c8331/w/sub1.csv',index=False)
