import pandas as pd, numpy as np
d=pd.read_csv('/tmp/e2/rfed9f43c/microfonos.csv'); x1=d.x1.values; x2=d.x2.values
L=60
def fit(a,b,s,e,L=L):
    # b[n] ~ sum_k h[k] a[n-k], k=-L..L
    idx=np.arange(s+L,e-L)
    M=np.stack([a[idx-k] for k in range(-L,L+1)],1)
    h,res,_,_=np.linalg.lstsq(M,b[idx],rcond=None)
    r=b[idx]-M@h
    return h, np.var(r)/np.var(b[idx])
hA,rA=fit(x1,x2,0,2000)
print('A resid',rA, 'peak k', np.argmax(np.abs(hA))-L, hA[np.argmax(np.abs(hA))])
# parametric: gain/delay via sinc
k=np.arange(-L,L+1)
best=None
for dd in np.arange(-50,50,0.01):
    s=np.sinc(k-dd); g=hA@s/(s@s); err=np.sum((hA-g*s)**2)
    if best is None or err<best[0]: best=(err,dd,g)
print('A param',best)
np.save('/tmp/e2/rfed9f43c/s/hA.npy',hA)
# windowed fits
W=1000
for s0 in range(0,32000-W+1,500):
    h,r=fit(x1,x2,s0,s0+W,L=30)
    i=np.argmax(np.abs(h))
    print(s0,round(r,4),i-30,round(h[i],3))
