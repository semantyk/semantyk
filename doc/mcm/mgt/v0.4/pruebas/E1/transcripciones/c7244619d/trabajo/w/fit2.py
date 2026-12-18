import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv');hi=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
for d,nm in[(lo,'lo'),(hi,'hi')]:
    lx,ly=np.log(d.x),np.log(d.y)
    for k in [1,2,3,4]:
        p=np.polyfit(lx,ly,k);r=ly-np.polyval(p,lx)
        print(nm,k,np.round(p,4),'rms',r.std()*np.sqrt(len(r)/(len(r)-k-1)))
x=np.r_[lo.x,hi.x];y=np.r_[lo.y,hi.y];L=np.log(x)
def model(p,L):
    lA,a,lB,b,ln=p;n=np.exp(ln)
    return np.logaddexp(n*(lA-a*L),n*(lB-b*L))/n
def res(p): return model(p,L)-np.log(y)
best=None
for ln0 in np.linspace(-3,3,13):
  for a0,b0 in [(1.6,0.84),(1.8,0.7),(2,0.6),(1.5,0.9)]:
    # init: amplitudes from end points
    lA0=np.log(lo.y[0])+a0*np.log(lo.x[0]); lB0=np.log(hi.y.iloc[-1])+b0*np.log(hi.x.iloc[-1])
    r=least_squares(res,[lA0,a0,lB0,b0,ln0])
    if best is None or r.cost<best.cost: best=r
print('best',best.x,'n',np.exp(best.x[4]),'rms',np.sqrt(2*best.cost/len(x)))
r=res(best.x);print('lo res',np.round(r[:40]*100,2));print('hi res',np.round(r[40:]*100,2))
np.save('w/best.npy',best.x)
