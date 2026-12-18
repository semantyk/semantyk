import numpy as np, pandas as pd
from scipy.optimize import least_squares
np.random.seed(0)
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); z=pd.read_csv('zona_x.csv')
X=np.r_[lo.x,hi.x]; Y=np.r_[lo.y,hi.y]; ly=np.log(Y)
L=lambda x:np.log(x)
def add(p,x): lA,a,lB,b=p; return np.logaddexp(lA-a*L(x),lB-b*L(x))
def add3(p,x): lA,a,lB,b,lC,c=p; return np.logaddexp(np.logaddexp(lA-a*L(x),lB-b*L(x)),lC-c*L(x))
def pmean(p,x):
    lA,a,lB,b,q=p; return 1/q*np.logaddexp(q*(lA-a*L(x)),q*(lB-b*L(x)))
def logistic(p,x):
    lA,a,lB,b,lx0,c=p; w=1/(1+np.exp(c*(L(x)-lx0)))
    return np.log(w*np.exp(lA-a*L(x))+(1-w)*np.exp(lB-b*L(x)))
def logblend(p,x):
    lA,a,lB,b,lx0,c=p; w=1/(1+np.exp(c*(L(x)-lx0)))
    return w*(lA-a*L(x))+(1-w)*(lB-b*L(x))
def expcut(p,x):
    lA,a,lB,b,lx0,c=p
    return np.logaddexp(lA-a*L(x)-np.exp(c*(L(x)-lx0)),lB-b*L(x))
def pmean_fix(p,x):
    lA,lB,q=p; return 1/q*np.logaddexp(q*(lA-1.75*L(x)),q*(lB-2/3*L(x)))
fams=[('add',add,[2,1.6,2.6,.8]),('add3',add3,[2,1.7,2.6,.7,1,1.2]),('pmean',pmean,[1,1.75,1.8,.68,.42]),
 ('logistic',logistic,[1,1.7,1.8,.7,-1,1]),('logblend',logblend,[1,1.7,1.8,.7,-1,1]),('expcut',expcut,[1,1.7,1.8,.7,-1,.5]),('pmeanfix',pmean_fix,[1,1.8,.42])]
def fit(f,p0,x,y):
    best=None
    for t in range(60):
        q=np.array(p0,float)+(np.random.randn(len(p0))*0.4 if t else 0)
        try:
            r=least_squares(lambda p:f(p,x)-y,q)
        except Exception: continue
        if not np.all(np.isfinite(r.fun)): continue
        if best is None or r.cost<best.cost: best=r
    return best
inner=((X<0.02)|(X>10)); outer=~inner
out={}
for n,f,p0 in fams:
    b=fit(f,p0,X,ly); res=b.fun
    bi=fit(f,p0,X[inner],ly[inner]); ext=f(bi.x,X[outer])-ly[outer]
    print(f'{n:9s} k={len(p0)} rms={np.sqrt(np.mean(res**2)):.4f} extrap_rms={np.sqrt(np.mean(ext**2)):.4f} p={np.round(b.x,4)}')
    out[n]=np.exp(f(b.x,z.x.values))
D=pd.DataFrame(out,index=z.x); print(D.round(3))
D.to_csv('/tmp/e1/c9a5bf50c/preds.csv')
