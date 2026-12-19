import sys,time; sys.path.insert(0,'.')
from q import mean_wait; from model import make
p=(1-0.76390)/(2.07184-0.76390)
V=make(k=21.18,p=p,mlo=0.76390,mhi=2.07184,c1=0.05886,c2=0.06044)
for rho,W in [(0.8,20),(0.8,30),(0.9,40),(0.95,80)]:
    t=time.time(); m,p0,it=mean_wait(*V[:2],*V[2:],rho,h=0.004,Wmax=W,tol=1e-15,maxit=20000); print(rho,W,m,it,time.time()-t)
