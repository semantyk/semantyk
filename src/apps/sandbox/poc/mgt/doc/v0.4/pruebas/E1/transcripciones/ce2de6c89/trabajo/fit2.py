import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv')
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values
z=pd.read_csv('zona_x.csv').x.values
def mgen(p,x):
    lA,a,lB,b,n=p
    t1=lA-a*np.log(x); t2=lB-b*np.log(x)
    # (y1^n+y2^n)^(1/n) in log
    return np.logaddexp(n*t1,n*t2)/n
def fit(fixn=None):
    best=None
    for a0 in [1.5,1.8,2.2]:
      for b0 in [0.5,0.7,0.9]:
        for n0 in ([fixn] if fixn else [0.3,0.5,1,2,-1,-0.5]):
          p0=[np.log(3),a0,np.log(15),b0,n0]
          f=(lambda p: mgen(np.r_[p,fixn],x)-np.log(y)) if fixn else (lambda p: mgen(p,x)-np.log(y))
          try:
            r=least_squares(f,p0[:4] if fixn else p0)
          except Exception as e: continue
          if best is None or r.cost<best.cost: best=r
    return best
r=fit(1.0); print('additive',r.x,np.sqrt(2*r.cost/len(x)))
p=np.r_[r.x,1.0]
res=mgen(p,x)-np.log(y); print('lo res',res[:40].std(),'hi',res[40:].std()); print(np.round(res*100,2))
r2=fit(); print('gen',r2.x,np.sqrt(2*r2.cost/len(x)))
res2=mgen(r2.x,x)-np.log(y); print(np.round(res2*100,2))
print(np.c_[z,np.exp(mgen(p,z)),np.exp(mgen(r2.x,z))])
print('---')
for fn in [0.3,0.4,0.5,0.6]:
    rr=fit(fn); print(fn, rr.x, np.sqrt(2*rr.cost/len(x)))
# bootstrap
rng=np.random.default_rng(0); preds=[]
yfit=np.exp(mgen(r2.x,x))
for i in range(200):
    yb=yfit*np.exp(rng.normal(0,0.005,len(x)))
    f=lambda p: mgen(p,x)-np.log(yb)
    rb=least_squares(f,r2.x)
    preds.append(mgen(rb.x,z))
preds=np.array(preds); print('boot rel sd',np.round(preds.std(0)*100,2))
# alternative: logistic blend in log-log slope: d ln y / d ln x = -a + (a-b) * sigmoid((lnx-l0)/w)
from scipy.integrate import cumulative_trapezoid
def malt(p,x):
    c,a,b,l0,w=p
    lx=np.log(x)
    # integral of sigmoid: w*log(1+exp((lx-l0)/w))
    return c - a*lx + (a-b)*w*np.logaddexp(0,(lx-l0)/w)
def ftanh(p): return malt(p,x)-np.log(y)
best=None
for w0 in [0.5,1,2]:
  for l00 in [-3,-1,0,1]:
    rr=least_squares(ftanh,[2,1.7,0.7,l00,w0])
    if best is None or rr.cost<best.cost: best=rr
print('softplus',best.x,np.sqrt(2*best.cost/len(x)))
print(np.round((malt(best.x,z)-mgen(r2.x,z))*100,2))
