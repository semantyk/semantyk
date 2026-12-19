import pandas as pd,numpy as np
from scipy.optimize import least_squares
d='/tmp/e1/cd9e61f3b/'
A=pd.read_csv(d+'fuente_A.csv');B=pd.read_csv(d+'fuente_B.csv')
LA,yA=A.L.values*1.0,A.y.values;LB,yB=B.L.values*1.0,B.y.values
# A alone: power law, and power law with correction
def r(p,L,y,f): return np.log(y)-np.log(f(p,L))
pl=lambda p,L: np.exp(p[0])*L**p[1]
s=least_squares(r,[1,1.7],args=(LA,yA,pl));print('A pow',s.x,np.std(s.fun)*np.sqrt(13/11))
plc=lambda p,L: np.exp(p[0])*L**p[1]*(1+p[2]/L)
s=least_squares(r,[1,1.7,0],args=(LA,yA,plc));print('A pow+1/L',s.x,np.std(s.fun))
s=least_squares(r,[1,1],args=(LB,yB,pl));print('B pow',s.x,np.std(s.fun))
lin=lambda p,L: p[0]*L+p[1]
s=least_squares(r,[49,0],args=(LB,yB,lin));print('B lin',s.x,np.std(s.fun))
s=least_squares(r,[1,1.7],args=(LA,yA,pl));print(np.round(s.fun*100,2))
s=least_squares(r,[1,1],args=(LB,yB,pl));print(np.round(s.fun*100,2))
for f,name,p0 in [(lambda p,L:p[0]*L*np.log(p[1]*L),'LlogL',[5,1]),(lambda p,L:p[0]*L**2/(L+p[1]),'L2/(L+b)',[30,10]),(lambda p,L:p[0]*L**2+p[1]*L,'quad',[1,1]),(lambda p,L:p[0]*L**2+p[1]*L+p[2],'quad3',[1,1,0])]:
  s=least_squares(r,p0,args=(LA,yA,f));print(name,s.x,np.std(s.fun),np.round(s.fun*100,2))
