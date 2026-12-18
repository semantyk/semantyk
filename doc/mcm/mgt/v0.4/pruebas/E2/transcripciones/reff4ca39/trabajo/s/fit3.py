import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv("conjunto_A.csv");B=pd.read_csv("conjunto_B.csv")
d=B;x=d.x.values;z=d.z.values;y=d.y.values
def fit(f,p0,name):
    best=None
    rng=np.random.default_rng(0)
    for t in range(30):
        p=np.array(p0)*(1+0.5*rng.standard_normal(len(p0))) if t else np.array(p0,float)
        try:
            r=least_squares(lambda p: (f(p,x,z)-y)/y,p,max_nfev=5000)
        except Exception: continue
        if best is None or r.cost<best.cost: best=r
    print(name,np.round(best.x,4),"sd",np.std(best.fun).round(4))
    return best
fit(lambda p,x,z: p[0]*x**p[1]+p[2]*z**p[3],[2,1.8,.1,1.8],"ax^p+bz^q")
fit(lambda p,x,z: p[0]*x**p[1]+p[2]*z**p[3]+p[4],[2,1.8,.1,1.8,0],"ax^p+bz^q+c")
fit(lambda p,x,z: p[0]*x**p[1]+p[2]*x*z**p[3],[2,1.6,.3,1],"ax^p+bxz^q")
fit(lambda p,x,z: p[0]*x**p[1]+p[2]*x**p[4]*z,[2,1.6,.3,1,1],"ax^p+bx^r z")
fit(lambda p,x,z: p[0]*x**p[1]+p[2]*np.exp(p[3]*z),[2,1.6,10,.05],"ax^p+b e^kz")
fit(lambda p,x,z: p[0]*x**p[1]*np.exp(p[3]*z)+p[2],[2,1.6,0,.04],"ax^p e^kz + c")
fit(lambda p,x,z: p[0]*x**p[1]*np.exp(p[3]*z)+p[2]*x,[2,1.6,0,.04],"ax^p e^kz + bx")
fit(lambda p,x,z: p[0]*x**p[1]*z**p[3]+p[2]*x**p[4],[2,1.6,1,.5,1],"ax^p z^q + bx^r")
fit(lambda p,x,z: p[0]*(x**p[1])*(1+p[2]/x)*(z+p[3]),[2,1.6,0,10],"misc")
fit(lambda p,x,z: (p[0]*x+p[1]*z+p[2])**p[3],[3,.5,0,1.5],"(ax+bz+c)^p")
fit(lambda p,x,z: (p[0]*x**p[4]+p[1]*z**p[5])**p[3],[3,.5,1,1.5,1,1],"(ax^r+bz^s)^p")
