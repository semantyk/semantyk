import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
M={
'sat':(lambda L,a,x:a*L**2/(1+L/x),[1.5,20]),
'wlc':(lambda L,a,x:a*x*(L-x*(1-np.exp(-L/x))),[3,10]),
'tanh':(lambda L,a,x:a*x*L*np.tanh(L/x),[1.5,10]),
'sqrt':(lambda L,a,x:a*L**2/np.sqrt(1+(L/x)**2),[1.5,20]),
'b175m1':(lambda L,a,x:a*L**1.75/(1+L/x)**0.75,[2,30]),
'b175m2':(lambda L,a,x:a*L**1.75/(1+(L/x)**2)**0.375,[2,30]),
'b1715m15':(lambda L,a,x:a*L**1.715/(1+(L/x)**1.5)**(0.715/1.5),[2,30]),
}
for n,(f,p0) in M.items():
  r=least_squares(lambda p:np.log(f(LB,*p))-np.log(yB),p0)
  p=r.x; ra=yA/f(LA,*p)
  print('%-10s'%n,np.round(p,3),'rmsB %.4f'%r.fun.std(),'A/pred mean %.4f sd %.4f'%(ra.mean(),ra.std()/ra.mean()),np.round(ra[[0,6,12]],3))
