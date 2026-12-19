import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c646ad882/fuente_A.csv'); B=pd.read_csv('/tmp/e1/c646ad882/fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values; LB,yB=B.L.values.astype(float),B.y.values
Lx=np.arange(30,151,10.)
models={
 'rat': (lambda p,L: p[0]*L**2/(L+p[1]), [35,16]),
 'rat+c': (lambda p,L: p[0]*L**2/(L+p[1])+p[2], [35,16,0]),
 'rat+bL': (lambda p,L: p[0]*L**2/(L+p[1])+p[2]*L, [35,16,0]),
 'exp': (lambda p,L: p[0]*L*(1-np.exp(-L/p[1])), [35,16]),
 'tanh': (lambda p,L: p[0]*L*np.tanh(L/p[1]), [35,16]),
 'sqrt': (lambda p,L: p[0]*L**2/np.sqrt(L**2+p[1]**2), [35,16]),
 'pow': (lambda p,L: p[0]*L**2/(L**p[2]+p[1])**(1/p[2]), [35,16,1]),
}
for name,(f,p0) in models.items():
    def res(q):
        p,k=q[:-1],q[-1]
        return np.r_[np.log(f(p,LA))-np.log(yA), np.log(k*f(p,LB))-np.log(yB)]
    r=least_squares(res,p0+[1.4])
    rA=res(r.x)[:len(LA)]; rB=res(r.x)[len(LA):]
    print(name, np.round(r.x,4), 'rmsA %.4f rmsB %.4f'%(rA.std(),rB.std()))
    print('   ', np.round(f(r.x[:-1],Lx),1))
    # A only
    rA_only=least_squares(lambda p: np.log(f(p,LA))-np.log(yA), p0)
    print('   Aonly',np.round(rA_only.x,3), np.round(f(rA_only.x,Lx),1))
