import numpy as np, pandas as pd
from scipy.optimize import curve_fit
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
models={
 'sat':(lambda L,a,L0:a*L**2/(1+L/L0),[1.5,30]),
 'sat_c':(lambda L,a,L0,c:a*L**2/(1+L/L0)+c,[1.5,30,0]),
 'sqrt':(lambda L,a,L0:a*L**2/np.sqrt(1+(L/L0)**2),[1.5,30]),
 'pow':(lambda L,a,b:a*L**b,[1,1.7]),
 'tanh':(lambda L,a,L0:a*L0*L*np.tanh(L/L0),[1.5,10]),
 'exp':(lambda L,a,L0:a*L0*(L-L0*(1-np.exp(-L/L0))),[1.5,10]),
 'log':(lambda L,a,b,c:a*L*np.log(L)+b*L+c,[1,1,0]),
}
for n,(f,p0) in models.items():
  try:
    p,_=curve_fit(f,LA,yA,p0=p0,sigma=yA,maxfev=20000)
    r=(f(LA,*p)/yA-1); pb=f(LB,*p); ratio=yB/pb
    print(n,p,'rmsA %.4f'%r.std(),'ratioB',np.round(ratio[[0,6,16]],4),'ratio sd %.4f'%(ratio.std()/ratio.mean()))
  except Exception as e: print(n,e)
print(yB/LB)
# linear fit B
pp=np.polyfit(LB,yB,1);print('B lin',pp, np.std(yB/np.polyval(pp,LB)-1))
