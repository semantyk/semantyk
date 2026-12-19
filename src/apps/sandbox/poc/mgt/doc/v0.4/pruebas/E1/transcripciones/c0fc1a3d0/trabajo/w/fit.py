import pandas as pd,numpy as np
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c0fc1a3d0/fuente_A.csv');B=pd.read_csv('/tmp/e1/c0fc1a3d0/fuente_B.csv')
La,ya=A.L.values.astype(float),A.y.values;Lb,yb=B.L.values.astype(float),B.y.values
Lx=np.arange(30,151,10.)
def wlc(L,c,P): return c*2*P*L*(1-P/L*(1-np.exp(-L/P)))
def m2(L,c,b): return c*L**2/(1+L/b)
def m3(L,c,b,n): return c*L**2/(1+(L/b)**n)**(1/n)
models={'wlc':(wlc,[1,10]),'rat':(m2,[1,10]),'gen':(m3,[1,10,1])}
for name,(f,p0) in models.items():
    # A only
    r=least_squares(lambda p:np.log(f(La,*p))-np.log(ya),p0,bounds=(1e-6,np.inf))
    print(name,'A only',r.x,'rms',np.std(r.fun), 'pred x',np.round(f(Lx,*r.x),1))
    print('  B ratio to Afit', np.round(yb/f(Lb,*r.x),3))
    # joint with scale k
    def res(p):
        return np.concatenate([np.log(f(La,*p[:-1]))-np.log(ya), np.log(p[-1]*f(Lb,*p[:-1]))-np.log(yb)])
    r2=least_squares(res,list(r.x)+[1],bounds=(1e-6,np.inf))
    fa=r2.fun[:len(La)];fb=r2.fun[len(La):]
    print(name,'joint',r2.x,'rmsA',np.sqrt(np.mean(fa**2)),'rmsB',np.sqrt(np.mean(fb**2)))
    print('  resA',np.round(fa*100,2));print('  resB',np.round(fb*100,2))
    print('  pred',np.round(f(Lx,*r2.x[:-1]),1))
