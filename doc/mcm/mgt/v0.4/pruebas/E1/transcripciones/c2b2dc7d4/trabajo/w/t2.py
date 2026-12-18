import sys,time; sys.path.insert(0,'.')
from q import mean_wait; from model import make
p=(1-0.76390)/(2.07184-0.76390)
V=make(k=21.18,p=p,mlo=0.76390,mhi=2.07184,c1=0.05886,c2=0.06044)
for rho,W in [(0.3,4),(0.5,6),(0.8,20)]:
  for h in [0.004,0.002,0.001]:
    t=time.time(); m,p0,it=mean_wait(*V[:2],*V[2:],rho,h=h,Wmax=W,tol=1e-12); print(rho,h,m,it,time.time()-t)
