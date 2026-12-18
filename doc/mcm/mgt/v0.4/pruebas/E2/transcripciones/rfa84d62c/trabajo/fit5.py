import numpy as np,pandas as pd
from scipy.signal import lfilter
from scipy.optimize import least_squares
a=pd.read_csv('entrenamiento.csv')
regs=[(g.u.values,g.y.values) for _,g in a.groupby('registro')]
def lin(p,u): return lfilter(np.r_[0,0,p[:2]],np.r_[1,p[2:4]],u)
x0=np.array([0.3099,0.0769,-1.5134,0.7476])
f=lambda z,q:z/(1+np.abs(z/q[0])**q[1])**(1/q[1])+q[2]*z
res=lambda p:np.concatenate([f(lin(p,u),p[4:])-y for u,y in regs])
r=least_squares(res,np.r_[x0,2.2,2.1,0.0]);print('rat+lin',(r.fun**2).sum().round(4),r.x.round(4))
# piecewise linear odd? use general monotone PWL with knots
p=np.r_[x0]
z=np.concatenate([lin(x0,u) for u,_ in regs]);Y=np.concatenate([y for _,y in regs])
knots=np.linspace(-2.9,2.9,15)
# hat basis
B=np.array([np.interp(z,knots,np.eye(len(knots))[i]) for i in range(len(knots))]).T
for it in range(1):
    v,*_=np.linalg.lstsq(B,Y,rcond=None)
print(np.round(knots,2));print(np.round(v,3))
print('slopes',np.round(np.diff(v)/np.diff(knots),3))
print('count per bin',np.histogram(z,knots)[0])
# residual autocorr for rat model
r2=least_squares(lambda p:np.concatenate([p[4]*np.tanh(lin(p,u)/p[4])-y for u,y in regs]),np.r_[x0,2.0])
e=r2.fun; print('acf',[np.corrcoef(e[:-k],e[k:])[0,1].round(3) for k in range(1,6)])
