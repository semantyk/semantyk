import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
LX=np.arange(30,151,10.)
M={
'L2/(1+L/x)^p':(lambda L,a,x,p:a*L**2/(1+L/x)**p,[1.5,10,1]),
'L2/log(L/x)':(lambda L,a,x:a*L**2/np.log(L/x),[10,0.5]),
'L2/log(1+L/x)':(lambda L,a,x:a*L**2/np.log(1+L/x),[1,1]),
'L log(1+L/x)':(lambda L,a,x:a*L*np.log(1+L/x),[10,1]),
'Lpow log':(lambda L,a,b,x:a*L**b*np.log(1+L/x),[10,1,1]),
'(L+c)^2/(1+L/x)':(lambda L,a,c,x:a*(L+c)**2/(1+L/x),[1.5,0,20]),
'L2/(1+L/x)+cL':(lambda L,a,c,x:a*L**2/(1+L/x)+c*L,[1.5,0,20]),
'aL^b+cL':(lambda L,a,b,c:a*L**b+c*L,[1,1.7,0]),
'L^b/(1+L/x)^(b-1)':(lambda L,a,b,x:a*L**b/(1+L/x)**(b-1),[2,1.8,30]),
'L2/(1+(L/x)^.5)^2':(lambda L,a,x:a*L**2/(1+(L/x)**.5)**2,[2,30]),
'L*sqrtL...':(lambda L,a,x:a*L*(np.sqrt(1+L/x)-1)*x,[1,1]),
'L2/(1+sqrt(L/x))':(lambda L,a,x:a*L**2/(1+np.sqrt(L/x)),[2,3]),
'L^1.5':(lambda L,a,c:a*L**1.5+c,[3,0]),
'L^1.5+L':(lambda L,a,c:a*L**1.5+c*L,[3,0]),
}
for n,(f,p0) in M.items():
  try:
    r=least_squares(lambda p:np.log(np.abs(f(LA,*p)))-np.log(yA),p0)
    p=r.x; ra=yB/f(LB,*p); t=np.polyfit(np.log(LB),np.log(ra),1)[0]
    print('%-22s'%n,np.round(p,4),'rmsA %.4f'%r.fun.std(),'kB %.4f sd %.4f trend %.4f'%(ra.mean(),ra.std()/ra.mean(),t))
  except Exception as e: print(n,e)
