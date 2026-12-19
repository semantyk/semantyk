import numpy as np,pandas as pd
from scipy.optimize import least_squares
from scipy.special import gammainc,gamma
A=pd.read_csv('/tmp/e1/c1cb7b7ce/fuente_A.csv');B=pd.read_csv('/tmp/e1/c1cb7b7ce/fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
Z=np.arange(30,151,10.)
def f2(L,p):
    a,al,xi,k=np.exp(p[0]),p[1],np.exp(p[2]),np.exp(p[3])
    return a*L**al*(1+(L/xi)**k)**((1-al)/k)
def fexp(L,p): # y = a*xi^(al-1)*L*(1-exp(-(L/xi)^m))^((al-1)/m)
    a,al,xi,m=np.exp(p[0]),p[1],np.exp(p[2]),np.exp(p[3])
    x=(L/xi)**m
    return a*L*xi**(al-1)*(-np.expm1(-x))**((al-1)/m)
def fsum(L,p): # 1/y^k = 1/(aL^al)^k + 1/(bL)^k  (harmonic-type)
    a,al,b,k=np.exp(p[0]),p[1],np.exp(p[2]),np.exp(p[3])
    return ((a*L**al)**-k+(b*L)**-k)**(-1/k)
def fsexp(L,p): # local slope s=1+(al-1)exp(-(L/xi)^m)
    a,al,xi,m=np.exp(p[0]),p[1],np.exp(p[2]),np.exp(p[3])
    x=(L/xi)**m
    # ln y = ln a + ln L + (al-1)*int_0^lnL exp(-(e^u/xi)^m) du  ; int = (1/m)*E1-ish; use numeric
    out=[]
    for l in np.atleast_1d(L):
        u=np.linspace(np.log(1.0),np.log(l),400)
        g=np.exp(-(np.exp(u)/xi)**m)
        out.append(np.trapz(g,u))
    return a*L*np.exp((al-1)*np.array(out))
fams={'f2':(f2,[0.9,1.74,4,0.4]),'fexp':(fexp,[0.9,1.74,4,-0.3]),'fsum':(fsum,[0.9,1.74,3.9,0.4]),'fsexp':(fsexp,[0.9,1.74,4,0])}
for nm,(f,p0) in fams.items():
  for cfix in [None,1.0]:
    def res(p):
        c=np.exp(p[-1]) if cfix is None else cfix
        q=p[:-1] if cfix is None else p
        return np.concatenate([np.log(f(LA,q)/yA),np.log(c*f(LB,q)/yB)])/0.005
    best=None
    for d in [-0.8,0,0.8]:
      for e in [-1,0,1]:
        q=list(p0);q[2]+=d;q[3]+=e
        if cfix is None:q=q+[0]
        try:s=least_squares(res,q)
        except Exception as ex: continue
        if best is None or s.cost<best.cost:best=s
    q=best.x[:-1] if cfix is None else best.x
    print(nm,'cfix',cfix,'chi2 %.1f'%(2*best.cost),np.round(best.x,3),'c=%.3f'%(np.exp(best.x[-1]) if cfix is None else 1))
    print('   ',np.round(f(Z,q),0))
