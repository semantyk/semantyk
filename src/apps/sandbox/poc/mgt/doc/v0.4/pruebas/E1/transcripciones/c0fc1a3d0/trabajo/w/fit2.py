import pandas as pd,numpy as np
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c0fc1a3d0/fuente_A.csv');B=pd.read_csv('/tmp/e1/c0fc1a3d0/fuente_B.csv')
La,ya=A.L.values.astype(float),A.y.values;Lb,yb=B.L.values.astype(float),B.y.values
Lx=np.arange(30,151,10.)
# A alone forms
def pw(L,c,a): return c*L**a
def pwo(L,c,a,d): return c*(L+d)**a
def quad(L,a,b,c): return a*L**2+b*L+c
for nm,f,p0 in [('pw',pw,[1,1.7]),('pwo',pwo,[1,1.7,0]),('quad',quad,[1,1,1])]:
    r=least_squares(lambda p:(f(La,*p)-ya)/ya,p0)
    print(nm,r.x,'rms%',100*np.sqrt(np.mean(r.fun**2)),np.round(r.fun*100,2))
    print('  x',np.round(f(Lx,*r.x),1),' B ratio',np.round(yb/f(Lb,*r.x),3)[[0,8,16]])
r=least_squares(lambda p:(pw(Lb,*p)-yb)/yb,[40,1]);print('B pw',r.x,100*np.sqrt(np.mean(r.fun**2)))
r=least_squares(lambda p:(p[0]*(Lb-p[1])-yb)/yb,[45,19]);print('B lin',r.x,100*np.sqrt(np.mean(r.fun**2)))
# crossover: c L^a / (1+(L/b)^n)^((a-1)/n), with k scale on B
def cr(L,c,a,b,n): return c*L**a/(1+(L/b)**n)**((a-1)/n)
for kfix in [None,1.0]:
    def res(p):
        k=p[-1] if kfix is None else kfix
        q=p[:4]
        return np.concatenate([(cr(La,*q)-ya)/ya,(k*cr(Lb,*q)-yb)/yb])
    best=None
    for b0 in [10,30,60,100,200]:
      for n0 in [0.5,1,2,4]:
        p0=[1,1.7,b0,n0]+([1] if kfix is None else [])
        try:
          r=least_squares(res,p0,bounds=([0,1,1,0.1]+([0] if kfix is None else []),[np.inf,3,1e4,20]+([np.inf] if kfix is None else [])))
        except Exception as e: continue
        if best is None or r.cost<best.cost: best=r
    r=best;fa=r.fun[:13];fb=r.fun[13:]
    print('cr k',kfix,r.x,'rmsA',100*np.sqrt(np.mean(fa**2)),'rmsB',100*np.sqrt(np.mean(fb**2)))
    print('  pred',np.round(cr(Lx,*r.x[:4]),1))
