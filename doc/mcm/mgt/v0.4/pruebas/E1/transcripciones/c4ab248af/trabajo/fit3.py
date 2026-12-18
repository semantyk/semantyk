import numpy as np, pandas as pd, warnings
warnings.filterwarnings('ignore')
from scipy.optimize import least_squares
from scipy.special import erf
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv')
d=pd.concat([lo,hi]); X=d.x.values; Y=d.y.values; L=np.log(X)
z=pd.read_csv('zona_x.csv').x.values; Lz=np.log(z)
from scipy.integrate import cumulative_trapezoid
grid=np.linspace(np.log(1e-3),np.log(200),20001)
def fromslope(sfun):
    def f(p,l):
        c=p[0]; s=sfun(p[1:],grid); I=np.concatenate([[0],cumulative_trapezoid(s,grid)])
        return c+np.interp(l,grid,I)
    return f
fams={
 'logistic':(fromslope(lambda q,g: -q[1]-(q[0]-q[1])/(1+np.exp((g-q[2])/q[3]))),[7,1.75,0.68,-0.8,0.5]),
 'erf':(fromslope(lambda q,g: -(q[0]+q[1])/2+(q[0]-q[1])/2*erf((g-q[2])/q[3])),[7,1.75,0.68,-0.8,1.]),
 'atan':(fromslope(lambda q,g: -(q[0]+q[1])/2+(q[0]-q[1])/np.pi*np.arctan((g-q[2])/q[3])),[7,1.75,0.68,-0.8,1.]),
 'algeb':(fromslope(lambda q,g: -(q[0]+q[1])/2+(q[0]-q[1])/2*((g-q[2])/q[3])/np.sqrt(1+((g-q[2])/q[3])**2)),[7,1.75,0.68,-0.8,1.]),
}
def pnorm(p,l):
    lA,a,lB,b,m=p; u=m*(lA-a*l); v=m*(lB-b*l); return np.logaddexp(u,v)/m
def sum3(p,l):
    return np.logaddexp(np.logaddexp(p[0]-p[1]*l,p[2]-p[3]*l),p[4]-p[5]*l)
fams['pnorm']=(pnorm,[0.96,1.75,1.83,0.68,0.42])
fams['sum3']=(sum3,[1,1.9,2,1.0,2.5,0.5])
out={}
for k,(f,p0) in fams.items():
    best=None
    for t in range(40):
        pp=np.array(p0)*(1+0.2*np.random.randn(len(p0))) if t else np.array(p0,float)
        try: r=least_squares(lambda p: f(p,L)-np.log(Y),pp,max_nfev=5000)
        except Exception: continue
        if np.all(np.isfinite(r.fun)) and (best is None or r.cost<best.cost): best=r
    res=best.fun; zz=np.exp(f(best.x,Lz)); out[k]=zz
    print(k,np.round(best.x,4),'rms %.5f'%np.sqrt(np.mean(res**2)))
ref=out['pnorm']
for k,v in out.items(): print(k,np.round(v/ref-1,3))
import itertools
avg=np.exp(np.mean([np.log(out[k]) for k in ['pnorm','erf','algeb','sum3']],axis=0))
pd.DataFrame({'x':pd.read_csv('zona_x.csv').x,'y':avg}).to_csv('resp.csv',index=False,float_format='%.6g')
