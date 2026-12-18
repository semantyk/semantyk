import sys; sys.path.insert(0,'.')
from q import mean_wait; from model import make
import time
for kw in [dict(),dict(k=22.6),dict(k=20),dict(ufam='norm'),dict(p=0.21,mlo=0.764,mhi=2.074)]:
  V=make(**kw); out=[]
  for rho in [0.11,0.15,0.3,0.5]:
    t=time.time(); m,p0,it=mean_wait(*V[:2],*V[2:],rho,h=0.002,Wmax=5); out.append('%.3g'%m)
  print(kw,out)
