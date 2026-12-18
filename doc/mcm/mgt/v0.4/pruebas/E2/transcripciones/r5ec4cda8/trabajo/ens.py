import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
b=pd.read_csv('bajo.csv'); a=pd.read_csv('alto.csv'); z=pd.read_csv('zona_x.csv',dtype=str)
x=np.r_[b.x,a.x]; y=np.r_[b.y,a.y]; ly=np.log(y); zx=z.x.astype(float).values; keys=list(z.x)
E=np.exp
M={
 'hn':(lambda q,x: E(q[0])*x/(E(q[1])+x+(x/E(q[2]))**E(q[3])),[1.534,-1.499,-0.0814,0.952]),
 'gB':(lambda q,x: E(q[0])*x/((1+x/E(q[1]))*(1+(x/E(q[2]))**E(q[3]))),np.log([20.6589,0.2427,0.8889,1.6223])),
 'gBh':(lambda q,x: E(q[0])*x**E(q[4])/((1+(x/E(q[1]))**E(q[4]))*(1+(x/E(q[2]))**E(q[3]))),np.log([23.94,0.1756,1.0318,1.6283,1.0313])),
 'hnh':(lambda q,x: E(q[0])*x**E(q[4])/(E(q[1])+x**E(q[4])+(x/E(q[2]))**E(q[3])),np.log([3.5162,0.1361,1.0503,2.6617,1.0471])),
 'gC':(lambda q,x: E(q[0])*x/(1+x/E(q[1]))/(1+x/E(q[2]))**E(q[3]),np.log([20.6773,0.6774,0.6774,1.7851])+np.array([0,0.01,-0.01,0])),
 'R3b':(lambda q,x: E(q[0])*x*(1+E(q[4])*x)/(1+E(q[1])*x+E(q[2])*x**2+E(q[3])*x**3),[3.024,1.368,1.705,0.693,-3.94]),
}
rng=np.random.default_rng(0)
means={};sds={};aics={}
for n,(f,p0) in M.items():
  p0=np.array(p0,float)
  with np.errstate(all='ignore'):
    r=least_squares(lambda p: np.log(f(p,x))-ly, p0, max_nfev=20000)
  base=f(r.x,zx); N=len(x);k=len(p0); aics[n]=N*np.log(2*r.cost/N)+2*k+2*k*(k+1)/(N-k-1)
  fit=np.log(f(r.x,x)); preds=[]
  for B in range(150):
    yb=fit+rng.normal(0,0.015,N)
    with np.errstate(all='ignore'):
      rb=least_squares(lambda p: np.log(f(p,x))-yb, r.x, max_nfev=5000)
    pb=f(rb.x,zx)
    if np.all(np.isfinite(pb)) and np.all(pb>0): preds.append(np.log(pb))
  P=np.array(preds); means[n]=np.log(base); sds[n]=P.std(0)
  print(n,'aicc',round(aics[n],1),'pred',np.round(base,3),'\n   relsd%',np.round(100*sds[n],1))
L=np.array(list(means.values())); S=np.array(list(sds.values()))
m=L.mean(0); between=L.std(0); within=np.sqrt((S**2).mean(0))
tot=np.sqrt(between**2+within**2)
yp=np.exp(m)
print('ens',np.round(yp,3)); print('between%',np.round(100*between,1)); print('within%',np.round(100*within,1))
sd=yp*tot*1.3
json.dump({'y':{k:float(v) for k,v in zip(keys,yp)},'sd':{k:float(v) for k,v in zip(keys,sd)},
 'nota':'Promedio (media geometrica, pesos iguales) de 6 formas que ajustan ambos regimenes a ~1-1.3% rms en log-y: MM x inhibicion de potencia (n~1.6), Haldane generalizado x/(K+x+(x/Ki)^n) n~2.6, variantes con exponente Hill, MM/(1+x/K)^n y racional x(1+ax)/cubica. Pendientes log-log: ~0.9 abajo, ~-1.6 arriba. sd = dispersion entre modelos + bootstrap parametrico (ruido 1.5%), inflada 1.3x por incertidumbre estructural.'},open('resp.json','w'),indent=1)
