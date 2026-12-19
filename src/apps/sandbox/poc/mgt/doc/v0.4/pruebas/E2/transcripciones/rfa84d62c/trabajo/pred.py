import numpy as np,pandas as pd,json
from scipy.signal import lfilter
from scipy.optimize import least_squares
a=pd.read_csv('entrenamiento.csv');b=pd.read_csv('prueba.csv')
regs=[(g.u.values,g.y.values) for _,g in a.groupby('registro')]
def lin(p,u): return lfilter(np.r_[0,0,p[:2]],np.r_[1,p[2:4]],u)
x0=np.array([0.3099,0.0769,-1.5134,0.7476])
M={'rat':(lambda z,q:z/(1+np.abs(z/q[0])**q[1])**(1/q[1]),[2.2,2.1]),
   'tanh_lin':(lambda z,q:q[0]*np.tanh(z*(1-q[1])/q[0])+q[1]*z,[1.75,0.066]),
   'gd':(lambda z,c:c[0]*2*np.arctan(np.tanh(z/c[0]/2)),[1.33]),
   'tanh':(lambda z,c:c[0]*np.tanh(z/c[0]),[1.97]),
   'atan':(lambda z,c:c[0]*np.arctan(z/c[0]),[1.79])}
N=3600;fits={}
for k,(f,q0) in M.items():
    r=least_squares(lambda p:np.concatenate([f(lin(p,u),p[4:])-y for u,y in regs]),np.r_[x0,q0])
    fits[k]=(r.x,(r.fun**2).sum(),4+len(q0))
smin=min(v[1] for v in fits.values());s2=smin/N
aic={k:v[1]/s2+2*v[2] for k,v in fits.items()};m=min(aic.values())
w={k:np.exp(-(aic[k]-m)/2) for k in aic};T=sum(w.values());w={k:w[k]/T for k in w}
print({k:round(v,3) for k,v in w.items()})
keys=[];P=[]
for rg,g in b.groupby('registro'):
    keys+= [f"{rg}:{n}" for n in g.n.values]
    P.append(np.array([M[k][0](lin(fits[k][0],g.u.values),fits[k][0][4:]) for k in M]))
P=np.concatenate(P,axis=1)  # models x 1200
W=np.array([w[k] for k in M])
mu=W@P;var=W@(P-mu)**2
# extra structural uncertainty: spread between tanh and rat as floor
spread=np.abs(P[list(M).index('rat')]-P[list(M).index('tanh')])
sd=np.sqrt(var+(0.5*spread)**2+(0.01+0.02*np.abs(mu))**2)
print('mean|y|',np.abs(mu).mean(),'mean sd',sd.mean(),'max|y|',np.abs(mu).max())
for k in M: print(k, 'rel diff vs ens',np.abs(P[list(M).index(k)]-mu).sum()/np.abs(mu).sum())
json.dump({'y':dict(zip(keys,map(float,mu))),'sd':dict(zip(keys,map(float,sd))),
 'nota':'Modelo Wiener: filtro IIR 2o orden con retardo 2 (residuos blancos) + no linealidad estática saturante impar. Ajuste conjunto por mínimos cuadrados de varias familias (racional z/(1+|z/c|^p)^(1/p), tanh+lineal, gudermanniana, tanh, atan); promedio ponderado por AIC para extrapolar a |z| hasta 7.6 (train <2.9). sd = dispersión entre modelos + piso.'},open('resp.json','w'))
