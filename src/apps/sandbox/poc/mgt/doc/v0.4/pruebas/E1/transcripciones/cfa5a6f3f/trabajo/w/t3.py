import numpy as np,pandas as pd,scipy.stats as st,sys
from lat import *
dx=0.01
hi=pd.read_csv('../regimen_alto.csv'); zx=pd.read_csv('../zona_x.csv').rho.values
def Vln(p,ratio=np.e,s=0.06):
    # medians a, a*ratio; mean 1
    a=1/(np.exp(s*s/2)*((1-p)+p*ratio))
    f=lambda x:(1-p)*st.lognorm(s,scale=a).pdf(x)+p*st.lognorm(s,scale=a*ratio).pdf(x)
    return pmf_from_pdf(f,dx,4), a
def run(k,pv,label):
    pu=pmf_from_pdf(st.gamma(k,scale=1/k).pdf,dx,3)
    h=np.array([wait_mean(r,pu,pv,dx)[0] for r in hi.rho])
    m=np.array([wait_mean(r,pu,pv,dx)[0] for r in zx])
    err=np.log(h/hi.y.values)
    print(label,'hi',np.round(h,4),'lnerr',np.round(err,3),'mean',round(err.mean(),4)); print('   mid',np.round(m,5),flush=True)
    return m
for p in (0.18,0.2):
  pv,a=Vln(p)
  for k in (19,20,21):
    run(k,pv,f'p={p} a={a:.4f} k={k}')
