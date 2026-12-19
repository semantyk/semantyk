import pandas as pd,numpy as np
from scipy.optimize import least_squares
from scipy.special import erf
from scipy.integrate import cumulative_trapezoid
A=pd.read_csv('/tmp/e1/c0fc1a3d0/fuente_A.csv');B=pd.read_csv('/tmp/e1/c0fc1a3d0/fuente_B.csv')
La,ya=A.L.values.astype(float),A.y.values;Lb,yb=B.L.values.astype(float),B.y.values
Lx=np.arange(30,151,10.)
xg=np.linspace(np.log(1),np.log(3000),4000)
def fromexp(expf):
    def f(L,lc,*p):
        e=expf(xg,*p); ly=cumulative_trapezoid(e,xg,initial=0)
        return np.exp(lc+np.interp(np.log(L),xg,ly))
    return f
fams={
 'logistic':(lambda x,a,m,x0,w: m+(a-m)/(1+np.exp((x-x0)/w)), [1.75,1,4,0.5]),
 'erf':(lambda x,a,m,x0,w: m+(a-m)*(1-erf((x-x0)/w))/2, [1.75,1,4,0.5]),
 'expL':(lambda x,a,m,b: m+(a-m)*np.exp(-np.exp(x)/b), [1.75,1,50]),
 'powL':(lambda x,a,m,b,n: m+(a-m)/(1+(np.exp(x)/b)**n), [1.75,1,50,1.5]),
 'gomp':(lambda x,a,m,x0,w: m+(a-m)*np.exp(-np.exp((x-x0)/w)), [1.75,1,4,0.5]),
 'gomp2':(lambda x,a,m,x0,w: a+(m-a)*np.exp(-np.exp(-(x-x0)/w)), [1.75,1,4,0.5]),
}
for mfix in [1.0,None]:
  for nm,(ef,p0) in fams.items():
    f=fromexp(ef)
    for kfix in [1.0,None]:
        def res(p):
            k=1.0 if kfix else p[-1]
            q=list(p[:len(p0)+1]) if not kfix else list(p)
            if mfix is not None: q=q[:2]+[mfix]+q[2:]
            q=q[:len(p0)+1]
            return np.concatenate([(f(La,*q)-ya)/ya,(k*f(Lb,*q)-yb)/yb])/0.005
        pp=[np.log(2.1)]+[v for i,v in enumerate(p0) if not (mfix is not None and i==1)]
        if not kfix: pp=pp+[1.0]
        best=None
        for jit in range(8):
            st=np.array(pp)*(1+0.2*np.random.randn(len(pp))*(jit>0))
            try: r=least_squares(res,st)
            except: continue
            if best is None or r.cost<best.cost: best=r
        p=list(best.x); k=1.0 if kfix else p.pop()
        if mfix is not None: p=p[:2]+[mfix]+p[2:]
        pr=f(Lx,*p)
        print(f'{nm:9s} m={mfix} k={round(k,3)} chi2={2*best.cost:6.1f}',np.round(p,3),np.round(pr[[0,3,6,9,12]],0))
