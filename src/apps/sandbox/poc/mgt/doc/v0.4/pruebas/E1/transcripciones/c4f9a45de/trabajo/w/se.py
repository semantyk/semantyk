import numpy as np,time
from sim import *
rng=np.random.default_rng(7)
k=20.5; p=0.8195; a=0.7639; b=(1-p*a)/(1-p); kv=278
r15=[]; nw=[]
for rep in range(8):
    X=gen(rng,10_000_000,k,p,a,b,kv,0.15)
    m,_=lindley_mean(X); r15.append(m)
    nw.append((X>0).sum())
print('rho .15',np.mean(r15),np.std(r15),nw)
for rho in [0.9,0.95]:
    X=gen(rng,10_000_000,k,p,a,b,kv,rho)
    W=[];w=0
    for i in range(10):
        m,w=lindley_mean(X[i*1_000_000:(i+1)*1_000_000],w); W.append(m)
    print(rho,np.mean(W),np.std(W)/np.sqrt(10))
