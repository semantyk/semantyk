import pandas as pd, numpy as np
from scipy.optimize import least_squares
from scipy.special import expit
A=pd.read_csv('/tmp/e1/cf0aa5129/fuente_A.csv');B=pd.read_csv('/tmp/e1/cf0aa5129/fuente_B.csv')
L=np.r_[A.L.values,B.L.values]*1.0; y=np.r_[A.y.values,B.y.values]
X=np.arange(30,151,10)*1.0
u=np.log(L); v=np.log(y); ux=np.log(X)
for deg in [3,4,5,6]:
    c=np.polyfit(u,v,deg); r=(np.polyval(c,u)-v)/0.005
    print('poly',deg,'chi2 %.1f'%np.sum(r**2),np.round(np.exp(np.polyval(c,ux)),0))
# sigmoid slope: v = c + b*u + (a-b)*w*log(1+exp(-(u-m)/w))*(-1)... integrate s(u)=b+(a-b)*expit(-(u-m)/w)
def g(p,uu):
    c,a,b,m,w=p
    # integral of expit(-(t-m)/w) dt = -w*log(1+exp(-(t-m)/w)) ... d/dt[-w*log1p(exp(-(t-m)/w))] = expit(-(t-m)/w)
    return c+b*uu+(a-b)*(-w*np.logaddexp(0,-(uu-m)/w))*(-1)*(-1)
best=None
for m0 in [3.5,4,4.5]:
  for w0 in [0.2,0.5,1]:
    r=least_squares(lambda p:(g(p,u)-v)/0.005,[0.5,1.75,1.0,m0,w0])
    if best is None or r.cost<best.cost: best=r
print('sig',2*best.cost,best.x,np.round(np.exp(g(best.x,ux)),0))
