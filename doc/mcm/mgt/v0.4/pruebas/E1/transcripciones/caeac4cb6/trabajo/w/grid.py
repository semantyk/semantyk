from model import *
import itertools
hi=[0.9,0.92,0.94,0.95]; obs=np.array([1.2484,1.616,2.2719,2.7695])
for k,p,b,cv in itertools.product([20,25],[0.18,0.2],[2.0,2.07],[0.06]):
    c=np.array(curve(hi,k,p,b,cv,N=5_000_000))
    print(k,p,b,cv,np.round(c,4),np.round(np.log(c/obs),3))
