import numpy as np,pandas as pd
from scipy.optimize import least_squares
from scipy.special import erf
from scipy.integrate import cumulative_trapezoid
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];lx=np.log(x);ly=np.log(y);zx=np.log(z.x.values)
G=np.linspace(-3,12,30001)
def slope_model(kind):
    def f(q,lxx):
        lA,al,be,l0,w=q;w=np.exp(w);u=(G-l0)/w
        if kind=='logistic': t=1/(1+np.exp(-u))
        if kind=='erf': t=(1+erf(u))/2
        if kind=='atan': t=0.5+np.arctan(u)/np.pi
        if kind=='alg': t=0.5+0.5*u/np.sqrt(1+u*u)
        sl=-al-(be-al)*t
        F=cumulative_trapezoid(sl,G,initial=0)
        return lA+np.interp(lxx,G,F)-np.interp(0,G,F)
    return f
out={}
for k in ['logistic','erf','atan','alg']:
    f=slope_model(k);best=None
    for w0 in [-1,-0.5,0,0.5]:
        r=least_squares(lambda q:f(q,lx)-ly,[6,.75,3.4,4.2,w0])
        if best is None or r.cost<best.cost: best=r
    r=best;pr=np.exp(f(r.x,zx));out[k]=pr
    print(k,r.x.round(4),'chi2',round(np.sum((r.fun/0.01)**2),1),pr[[0,8,12,16,24]].round(3))
