import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv');hi=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
for d,nm in[(lo,'lo'),(hi,'hi')]:
    lx,ly=np.log(d.x),np.log(d.y)
    p1=np.polyfit(lx,ly,1);p2=np.polyfit(lx,ly,2)
    r1=ly-np.polyval(p1,lx);r2=ly-np.polyval(p2,lx)
    print(nm,p1,p2,'rms1',r1.std(),'rms2',r2.std())
x=np.r_[lo.x,hi.x];y=np.r_[lo.y,hi.y]
def model(p,x):
    lA,a,lB,b,ln=p;n=np.exp(ln)
    t1=n*(lA-a*np.log(x));t2=n*(lB-b*np.log(x))
    return np.logaddexp(t1,t2)/n
def res(p): return model(p,x)-np.log(y)
best=None
for ln0 in np.linspace(-2,2,9):
    r=least_squares(res,[np.log(1.5),1.5,np.log(17),0.85,ln0])
    if best is None or r.cost<best.cost: best=r
    print(ln0,r.x,np.exp(r.x[4]),r.cost)
# fixed n=1
def res1(p): return model(list(p)+[0],x)-np.log(y)
r1=least_squares(res1,[np.log(1.5),1.5,np.log(17),0.85]);print('n=1',r1.x,r1.cost)
print('best',best.x,np.exp(best.x[4]),best.cost)
J=best.jac;cov=np.linalg.inv(J.T@J)*2*best.cost/(len(x)-5);print('se',np.sqrt(np.diag(cov)))
