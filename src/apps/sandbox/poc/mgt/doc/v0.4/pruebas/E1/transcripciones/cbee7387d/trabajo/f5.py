import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
zx=np.arange(30,151,10.)
def lm(L,la,al,lxi,lp,be): 
    p=np.exp(lp); return la+al*np.log(L)+(be-al)/p*np.logaddexp(0,p*(np.log(L)-lxi))
def res(th,lk,befix):
    if befix is None: la,al,lxi,lp,be=th
    else: la,al,lxi,lp=th; be=befix
    rA=lm(LA,la,al,lxi,lp,be)-np.log(yA); rB=lm(LB,la,al,lxi,lp,be)+lk-np.log(yB)
    return np.concatenate([rA,rB])/0.005
for befix in [1.0,None]:
  print('beta',befix)
  for k in [0.3,0.5,0.7,0.8,0.9,1.0,1.1,1.25,1.5,2,3]:
    best=None
    for lxi0 in np.log([20,40,60,100,200,400]):
      for lp0 in np.log([0.7,1.5,3,8]):
        th0=[0.78,1.715,lxi0,lp0]+([1.0] if befix is None else [])
        try: r=least_squares(res,th0,args=(np.log(k),befix))
        except Exception: continue
        if best is None or r.cost<best.cost: best=r
    th=best.x; be=th[4] if befix is None else befix
    pred=np.exp(lm(zx,*th[:4],be))
    print(f'k={k} chi2={2*best.cost:.1f} al={th[1]:.3f} xi={np.exp(th[2]):.1f} p={np.exp(th[3]):.2f} be={be:.3f}',np.round(pred[[0,3,6,9,12]],0))
