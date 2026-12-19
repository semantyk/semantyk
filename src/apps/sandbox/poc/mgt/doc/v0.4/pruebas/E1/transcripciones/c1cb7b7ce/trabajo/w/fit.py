import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c1cb7b7ce/fuente_A.csv');B=pd.read_csv('/tmp/e1/c1cb7b7ce/fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
Z=np.arange(30,151,10.)
def rep(name,f,p0,useB=True,cfree=False):
    def res(p):
        r=[np.log(f(LA,p[:-1] if cfree else p))-np.log(yA)]
        if useB:
            c=np.exp(p[-1]) if cfree else 1
            r.append(np.log(c*f(LB,p[:-1] if cfree else p))-np.log(yB))
        return np.concatenate(r)
    s=least_squares(res,p0)
    rA=res(s.x)[:len(LA)];rB=res(s.x)[len(LA):]
    pp=s.x[:-1] if cfree else s.x
    print(name,np.round(s.x,4),'rmsA %.4f rmsB %.4f'%(rA.std(),rB.std() if len(rB) else 0))
    print('  Z',np.round(f(Z,pp),1))
    return s
# power law A only
rep('powA',lambda L,p:np.exp(p[0])*L**p[1],[1,1.7],useB=False)
rep('powA2',lambda L,p:np.exp(p[0]+p[1]*np.log(L)+p[2]*np.log(L)**2),[1,1.7,0],useB=False)
rep('powB',lambda L,p:np.exp(p[0])*L**p[1],[4,1],useB=False) if False else None
# L^2/(1+L/xi)
f1=lambda L,p:np.exp(p[0])*L**2/(1+L/np.exp(p[1]))
rep('L2/(1+L/xi) c=1',f1,[0,2.5])
rep('L2/(1+L/xi) A only',f1,[0,2.5],useB=False)
rep('L2/(1+L/xi) c free',f1,[0,2.5,0],cfree=True)
# general crossover alpha->1, k
def f2(L,p):
    a,al,xi,k=np.exp(p[0]),p[1],np.exp(p[2]),np.exp(p[3])
    return a*L**al*(1+(L/xi)**k)**((1-al)/k)
rep('cross c=1',f2,[0,1.8,3,0])
rep('cross c free',f2,[0,1.8,3,0,0],cfree=True)
# general exponent at large beta
def f3(L,p):
    a,al,xi,k,be=np.exp(p[0]),p[1],np.exp(p[2]),np.exp(p[3]),p[4]
    return a*L**al*(1+(L/xi)**k)**((be-al)/k)
rep('cross beta c=1',f3,[0,1.8,3,0,1])
# linear B
s=np.polyfit(LB,yB,1);print('linB',s, np.std(yB/np.polyval(s,LB)-1))
s=np.polyfit(LB,yB,2);print('quadB',s, np.std(yB/np.polyval(s,LB)-1))
