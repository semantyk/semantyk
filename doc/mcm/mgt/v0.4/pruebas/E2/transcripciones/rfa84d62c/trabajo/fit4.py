import numpy as np,pandas as pd
from scipy.signal import lfilter
from scipy.optimize import least_squares
from scipy.special import erf
a=pd.read_csv('entrenamiento.csv')
regs=[(g.u.values,g.y.values) for _,g in a.groupby('registro')]
D=2
def lin(p,u):
    return lfilter(np.r_[0,0,p[:2]],np.r_[1,p[2:4]],u)
x0=np.array([0.3099,0.0769,-1.5134,0.7476])
for P in [1.0,1.5,1.8,2.0,2.2,2.5,3,4]:
    f=lambda z,c:z/(1+np.abs(z/c)**P)**(1/P)
    res=lambda p:np.concatenate([f(lin(p,u),p[4])-y for u,y in regs])
    r=least_squares(res,np.r_[x0,2.0]);print('p',P,'SSE',(r.fun**2).sum().round(4),'c',r.x[4].round(3),'f(7)',f(7,r.x[4]).round(3),'f(5)',f(5,r.x[4]).round(3))
for name,f in [('erf',lambda z,c:c*erf(z/c*np.sqrt(np.pi)/2)),('tanh',lambda z,c:c*np.tanh(z/c)),('atan',lambda z,c:c*np.arctan(z/c)),('gd',lambda z,c:c*2*np.arctan(np.tanh(z/c/2)))]:
    res=lambda p:np.concatenate([f(lin(p,u),p[4])-y for u,y in regs])
    r=least_squares(res,np.r_[x0,2.0]);print(name,'SSE',(r.fun**2).sum().round(4),'c',r.x[4].round(3),'f(7)',f(7,r.x[4]).round(3),'f(5)',f(5,r.x[4]).round(3))
