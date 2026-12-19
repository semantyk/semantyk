import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); z=pd.read_csv('zona_x.csv')
X=np.r_[lo.x,hi.x]; Y=np.r_[lo.y,hi.y]; lx=np.log(X); ly=np.log(Y)
def add(p,x): lA,a,lB,b=p; return np.log(np.exp(lA)*x**-a+np.exp(lB)*x**-b)
def sbpl(p,x): lA,a,b,lx0,c=p; return lA - a*np.log(x) + (a-b)/c*np.log1p((x/np.exp(lx0))**c)
def gen(p,x): # (y1^-n + y2^-n)^(-1/n) power-mean
    lA,a,lB,b,n=p; l1=lA-a*np.log(x); l2=lB-b*np.log(x)
    return -1/n*np.logaddexp(-n*l1,-n*l2)
fits={}
for name,f,p0 in [('add',add,[0,1.6,1,0.8]),('sbpl',sbpl,[0,1.7,0.7,np.log(0.3),1]),('gen',gen,[0,1.7,1,0.7,-1])]:
    best=None
    for t in range(40):
        q=np.array(p0)+np.random.randn(len(p0))*0.5 if t else np.array(p0,float)
        try:r=least_squares(lambda p:f(p,X)-ly,q)
        except: continue
        if best is None or r.cost<best.cost: best=r
    res=f(best.x,X)-ly
    print(name,best.x,'rms',np.sqrt(np.mean(res**2)),'lo',np.sqrt(np.mean(res[:40]**2)),'hi',np.sqrt(np.mean(res[40:]**2)))
    fits[name]=np.exp(f(best.x,z.x.values))
print(pd.DataFrame(fits,index=z.x))
