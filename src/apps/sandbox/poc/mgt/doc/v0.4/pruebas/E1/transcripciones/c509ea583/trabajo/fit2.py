import numpy as np, pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('regimen_bajo.csv'); a=pd.read_csv('regimen_alto.csv')
d=pd.concat([b,a]); x=d.x.values; y=d.y.values; lx=np.log(x); ly=np.log(y)
def m_pn(p,lx):
    lA,al,lB,be,ln=p; n=np.exp(ln)
    t1=n*(lA-al*lx); t2=n*(lB-be*lx)
    return np.logaddexp(t1,t2)/n
def m_sum(p,lx): return m_pn(list(p)+[0.0],lx)
for name,f,p0 in [('sum',m_sum,[2,1.6,3,0.8]),('pn',m_pn,[2,1.6,3,0.8,0.0])]:
    best=None
    for ln0 in ([0] if name=='sum' else [-2,-1,-0.5,0,0.5,1,2]):
        pp=list(p0) if name=='sum' else p0[:4]+[ln0]
        r=least_squares(lambda p:f(p,lx)-ly,pp)
        if best is None or r.cost<best.cost: best=r
    res=best.fun
    print(name,best.x,'rms',np.std(res),'bajo',np.std(res[:len(b)]),'alto',np.std(res[len(b):]))
    if name=='pn': print('n=',np.exp(best.x[4]))
    # also negative n (harmonic-like)
