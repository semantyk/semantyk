import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
LX=np.arange(30,151,10.)
# local exponents A
print(np.round(np.diff(np.log(yA))/np.diff(np.log(LA)),3))
pa=np.polyfit(np.log(LA),np.log(yA),1);print('powA',pa,np.std(np.log(yA)-np.polyval(pa,np.log(LA))))
pa2=np.polyfit(np.log(LA),np.log(yA),2);print('quadlogA',pa2)
for deg in [1,2]:
  p=np.polyfit(LB,yB,deg);print('B deg',deg,p,np.std(yB/np.polyval(p,LB)-1))
def f(L,a,b,xi,m): return a*L**b*(1+(L/xi)**m)**(-(b-1)/m)
for m in [0.5,1,2,4,None]:
  def res(p):
    a,b,lxi,lk=p[:4]; mm=m if m else p[4]
    return np.r_[np.log(f(LA,a,b,np.exp(lxi),mm))-np.log(yA), np.log(np.exp(lk)*f(LB,a,b,np.exp(lxi),mm))-np.log(yB)]
  p0=[2.18,1.715,np.log(30),0]+([1] if m is None else [])
  r=least_squares(res,p0,bounds=([0,1,0,-3]+([0.1] if m is None else []),[10,3,10,3]+([20] if m is None else [])))
  a,b,lxi,lk=r.x[:4]; mm=m if m else r.x[4]
  rr=r.fun; print('m',m,'a %.3f b %.4f xi %.2f k %.4f mm %.3f'%(a,b,np.exp(lxi),np.exp(lk),mm),'rmsA %.4f rmsB %.4f'%(rr[:13].std(),rr[13:].std()))
  print('  X',np.round(f(LX,a,b,np.exp(lxi),mm),1))
