import numpy as np,pandas as pd,scipy.stats as st,sys
from lat import *
dx=0.01
hi=pd.read_csv('../regimen_alto.csv'); zx=pd.read_csv('../zona_x.csv').rho.values
def V(p=0.2,m1=0.75,m2=2.0,c=0.06):
    return pmf_from_pdf(lambda x:(1-p)*st.norm(m1,m1*c).pdf(x)+p*st.norm(m2,m2*c).pdf(x),dx,4)
def run(k,pv,label):
    pu=pmf_from_pdf(st.gamma(k,scale=1/k).pdf,dx,3)
    h=np.array([wait_mean(r,pu,pv,dx)[0] for r in hi.rho])
    m=np.array([wait_mean(r,pu,pv,dx)[0] for r in zx])
    err=np.log(h/hi.y.values)
    print(label,'hi',np.round(h,4),'lnerr',np.round(err,3)); print('   mid',np.round(m,5))
    return m
for k in (18,20,22):
    run(k,V(),f'k={k}')
