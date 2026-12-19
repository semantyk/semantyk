import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA=A.L.values.astype(float);yA=A.y.values;LB=B.L.values.astype(float);yB=B.y.values
models={
 'aL2/(L+L0)':(lambda p,L:p[0]*L**2/(L+p[1]),[30,15]),
 'aL2/(L+L0)+c':(lambda p,L:p[0]*L**2/(L+p[1])+p[2],[30,15,0]),
 'aL2/sqrt(L2+L0^2)':(lambda p,L:p[0]*L**2/np.sqrt(L**2+p[1]**2),[30,15]),
 'aL(1-exp(-L/x))':(lambda p,L:p[0]*L*(1-np.exp(-L/p[1])),[30,15]),
 'aL^b':(lambda p,L:p[0]*L**p[1],[1,1.5]),
 'aL^b+cL':(lambda p,L:p[0]*L**p[1]+p[2]*L,[1,1.5,1]),
 'aL^2/(L+L0)^k... gen':(lambda p,L:p[0]*L**2/(1+(L/p[1])**p[2])**(1/p[2]),[3,15,1]),
 'aL+bL lnL+c':(lambda p,L:p[0]*L+p[1]*L*np.log(L)+p[2],[1,1,0]),
 'aL2/(L+L0)+bL':(lambda p,L:p[0]*L**2/(L+p[1])+p[2]*L,[30,15,0]),
}
def res(f,p,L,y): return np.log(f(p,L))-np.log(y)
for nm,(f,p0) in models.items():
  out=[]
  for lab,L,y in [('A',LA,yA),('B',LB,yB)]:
    try:
      r=least_squares(lambda p:res(f,p,L,y),p0,max_nfev=20000)
      out.append((lab,np.round(r.x,4),round(np.sqrt(np.mean(r.fun**2))*100,3)))
    except Exception as e: out.append((lab,'err',str(e)[:40]))
  # joint, no scale
  try:
    r=least_squares(lambda p:np.r_[res(f,p,LA,yA),res(f,p,LB,yB)],p0,max_nfev=20000)
    rA=np.sqrt(np.mean(res(f,r.x,LA,yA)**2))*100; rB=np.sqrt(np.mean(res(f,r.x,LB,yB)**2))*100
    j=('joint',np.round(r.x,4),round(rA,3),round(rB,3))
  except Exception as e: j=('joint err',)
  # joint with scale on B
  try:
    r2=least_squares(lambda p:np.r_[res(f,p[:-1],LA,yA),res(f,p[:-1],LB,yB)-p[-1]],list(p0)+[0],max_nfev=20000)
    rA=np.sqrt(np.mean(res(f,r2.x[:-1],LA,yA)**2))*100; rB=np.sqrt(np.mean((res(f,r2.x[:-1],LB,yB)-r2.x[-1])**2))*100
    j2=('jointScale',np.round(r2.x,4),'factor',round(np.exp(-r2.x[-1]),4),round(rA,3),round(rB,3))
  except Exception as e: j2=('js err',)
  print(nm);print('  ',out);print('  ',j);print('  ',j2)
