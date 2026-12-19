import numpy as np, pandas as pd
A=pd.read_csv('../fuente_A.csv');L=A.L.values.astype(float);y=A.y.values
B=pd.read_csv('../fuente_B.csv');LB=B.L.values.astype(float);yB=B.y.values
print('local slopes A', np.round(np.diff(np.log(y))/np.diff(np.log(L)),3))
print('local slopes B', np.round(np.diff(np.log(yB))/np.diff(np.log(LB)),3))
for deg in [1,2,3]:
  c=np.polyfit(np.log(L),np.log(y),deg); r=np.log(y)-np.polyval(c,np.log(L)); print(deg,c,r.std())
cB=np.polyfit(np.log(LB),np.log(yB),1); print('B powerlaw',cB, (np.log(yB)-np.polyval(cB,np.log(LB))).std())
for deg in [2,3]:
  c=np.polyfit(L,y,deg); print('poly',deg,c,(y/np.polyval(c,L)-1).std())
# L log L forms
for name,X in [('L lnL',L*np.log(L)),('L^2',L**2)]:
  pass
# y = a L ln(L/b)?
from scipy.optimize import curve_fit
f=lambda L,a,b: a*L*np.log(L/b)
p,_=curve_fit(f,L,y,p0=[10,1]); print('A LlnL',p,(y/f(L,*p)-1).std())
p,_=curve_fit(f,LB,yB,p0=[10,1]); print('B LlnL',p,(yB/f(LB,*p)-1).std())
f2=lambda L,a,b: a*L**b
p,_=curve_fit(f2,L,y,p0=[1,1.5]); print('A pow',p,(y/f2(L,*p)-1).std())
