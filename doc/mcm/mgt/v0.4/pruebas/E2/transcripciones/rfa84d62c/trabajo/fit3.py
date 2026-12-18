import numpy as np,pandas as pd
from scipy.signal import lfilter
from scipy.optimize import least_squares
a=pd.read_csv('entrenamiento.csv')
regs=[(g.u.values,g.y.values) for _,g in a.groupby('registro')]
Y=np.concatenate([y for _,y in regs])
D=2;na=nb=2
def lin(p,u):
    b=np.concatenate([np.zeros(D),p[:nb]]);aa=np.concatenate([[1],p[nb:nb+na]])
    return lfilter(b,aa,u)
def asym(z,q): c=np.where(z>0,q[0],q[1]); return c*np.tanh(z/c)
NL={
 'tanh':(lambda z,q:q[0]*np.tanh(z/q[0]),[2.0]),
 'tanh_asym':(asym,[2.0,2.0]),
 'tanh_lin':(lambda z,q:q[0]*np.tanh(z*(1-q[1])/q[0])+q[1]*z,[2.0,0.0]),
 'rat':(lambda z,q:z/(1+np.abs(z/q[0])**q[1])**(1/q[1]),[2.0,2.0]),
 'atan':(lambda z,q:q[0]*np.arctan(z/q[0]),[2.0]),
}
out={}
for k,(f,q0) in NL.items():
    p0=np.concatenate([[0.3,0.3],[-1.2,0.5],q0])
    res=lambda p:np.concatenate([f(lin(p,u),p[4:])-y for u,y in regs])
    r=least_squares(res,p0,max_nfev=3000)
    rr=res(r.x);out[k]=r.x
    zmax=max(np.abs(lin(r.x,u)).max() for u,_ in regs)
    print(k,'rms',np.sqrt(np.mean(rr**2)).round(5),'SSE',(rr**2).sum().round(4),np.round(r.x,4),'zmax train',zmax.round(2))
np.save('params.npy',out,allow_pickle=True)
b=pd.read_csv('prueba.csv')
for k in ['tanh','rat','atan','tanh_lin','tanh_asym']:
    p=out[k];zt=[lin(p,g.u.values) for _,g in b.groupby('registro')]
    print(k,'test z range',[ (z.min().round(2),z.max().round(2)) for z in zt])
