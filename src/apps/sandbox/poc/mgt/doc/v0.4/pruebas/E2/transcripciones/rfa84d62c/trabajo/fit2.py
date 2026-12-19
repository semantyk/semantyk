import numpy as np,pandas as pd
from scipy.signal import lfilter
from scipy.optimize import least_squares
a=pd.read_csv('entrenamiento.csv')
regs=[(g.u.values,g.y.values) for _,g in a.groupby('registro')]
D=2
def lin(p,u,na,nb):
    b=np.concatenate([np.zeros(D),p[:nb]]);aa=np.concatenate([[1],p[nb:nb+na]])
    return lfilter(b,aa,u)
NL={
 'tanh':(lambda z,q:q[0]*np.tanh(z/q[0]),[2.0]),
 'atan':(lambda z,q:q[0]*np.arctan(z/q[0]),[2.0]),
 'rat':(lambda z,q:z/(1+np.abs(z/q[0])**q[1])**(1/q[1]),[2.0,2.0]),
 'cub':(lambda z,q:z+q[0]*z**3,[0.0]),
 'cub5':(lambda z,q:z+q[0]*z**3+q[1]*z**5,[0.0,0.0]),
 'sinhinv':(lambda z,q:q[0]*np.arcsinh(z/q[0]),[1.0]),
 'lin':(lambda z,q:z,[]),
}
import sys
for na,nb in [(2,2),(3,3),(4,4)]:
  for k,(f,q0) in NL.items():
    p0=np.concatenate([[0.3]+[0]*(nb-1),[-1.2,0.5]+[0]*(na-2),q0])
    def res(p):
        return np.concatenate([f(lin(p,u,na,nb),p[na+nb:])-y for u,y in regs])
    best=None
    for s in range(6):
        pp=p0.copy()
        if s: pp[:na+nb]+=np.random.RandomState(s).randn(na+nb)*0.1
        try:
            r=least_squares(res,pp,max_nfev=4000)
        except Exception as e: continue
        if best is None or r.cost<best.cost: best=r
    rr=res(best.x);Y=np.concatenate([y for _,y in regs])
    print(na,nb,k,'rms',np.sqrt(np.mean(rr**2)).round(5),'rel',(np.abs(rr).sum()/np.abs(Y).sum()).round(5),np.round(best.x[na+nb:],4))
    sys.stdout.flush()
