import numpy as np,pandas as pd,scipy.stats as st
from lat import *
from mc import ymc
dx=0.004
hi=pd.read_csv('../regimen_alto.csv'); zx=pd.read_csv('../zona_x.csv').rho.values
k=20.3;p=0.18;r=2.714;s=0.059
a=1/(np.exp(s*s/2)*((1-p)+p*r))
f=lambda x:(1-p)*st.lognorm(s,scale=a).pdf(x)+p*st.lognorm(s,scale=a*r).pdf(x)
pu=pmf_from_pdf(st.gamma(k,scale=1/k).pdf,dx,3); pv=pmf_from_pdf(f,dx,4)
h=np.array([wait_mean(x,pu,pv,dx)[0] for x in hi.rho]); m=np.array([wait_mean(x,pu,pv,dx)[0] for x in zx])
print('hi lnerr',np.round(np.log(h/hi.y.values),4))
su=lambda rng,N: rng.gamma(k,1/k,N)
def sv(rng,N):
    q=rng.random(N)<p; return np.where(q,a*r,a)*np.exp(s*rng.normal(size=N))
for i in (0,4,10):
    print(zx[i], m[i], ymc(zx[i],su,sv,N=20_000_000,reps=2,seed=7))
pd.DataFrame({'rho':zx,'y':np.round(m,7)}).to_csv('../resp_final.csv',index=False)
print(open('../resp_final.csv').read())
