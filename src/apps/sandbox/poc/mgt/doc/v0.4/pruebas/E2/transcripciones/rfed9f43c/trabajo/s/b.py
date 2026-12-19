import pandas as pd, numpy as np
d=pd.read_csv('/tmp/e2/rfed9f43c/microfonos.csv'); x1=d.x1.values; x2=d.x2.values
def fit(a,b,s,e,L):
    idx=np.arange(s+L,e-L)
    M=np.stack([a[idx-k] for k in range(-L,L+1)],1)
    h=np.linalg.lstsq(M,b[idx],rcond=None)[0]
    r=b[idx]-M@h
    return h, np.var(r)/np.var(b[idx])
for s0 in range(10000,12000,100):
    h,r=fit(x1,x2,s0,s0+300,25); print(s0,round(r,4))
for s0 in range(22000,24000,100):
    h,r=fit(x1,x2,s0,s0+300,25); print(s0,round(r,4))
