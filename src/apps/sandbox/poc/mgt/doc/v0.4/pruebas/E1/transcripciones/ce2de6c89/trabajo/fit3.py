import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.special import erf
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv')
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values
z=pd.read_csv('zona_x.csv').x.values
G=np.linspace(np.log(1e-4),np.log(1e3),20001)
def make(sfun):
    def m(p,xx):
        c,a,b,l0,w=p
        s=-a+(a-b)*sfun((G-l0)/w)
        I=np.concatenate([[0],np.cumsum((s[1:]+s[:-1])/2*np.diff(G))])
        return c+np.interp(np.log(xx),G,I)
    return m
fams={'logistic':lambda t:1/(1+np.exp(-t)),'erf':lambda t:(1+erf(t))/2,'atan':lambda t:0.5+np.arctan(t)/np.pi,'alg':lambda t:0.5+0.5*t/np.sqrt(1+t*t)}
out={}
for k,sf in fams.items():
    m=make(sf); best=None
    for w0 in [0.5,1,2,3]:
      for l00 in [-3,-1,0,1]:
        rr=least_squares(lambda p:m(p,x)-np.log(y),[2,1.7,0.7,l00,w0])
        if best is None or rr.cost<best.cost: best=rr
    out[k]=m(best.x,z); print(k,best.x,np.sqrt(2*best.cost/len(x)))
for k in out: print(k,np.round((out[k]-out['logistic'])*100,2))
