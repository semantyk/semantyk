import numpy as np, sys
sys.path.insert(0,'.')
from model import *
from scipy import stats, integrate
k=20.5;p=0.1805;mu1=-0.27105;s1=0.0588;s2=0.0604
m1=np.exp(mu1+s1**2/2); m2=(1-(1-p)*m1)/p; mu2=np.log(m2)-s2**2/2
Vh=stats.lognorm(s2,0,np.exp(mu2)); Ul=stats.gamma(k,0,1/k)
r=0.15
P=p*integrate.quad(lambda x: Ul.pdf(x)*Vh.sf(x/r),0,1,limit=200)[0]
print(P, low(r,k,p,mu1,s1,s2)/P, P*1e7)
