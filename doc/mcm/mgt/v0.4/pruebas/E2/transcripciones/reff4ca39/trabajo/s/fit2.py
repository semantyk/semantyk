import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv("conjunto_A.csv");B=pd.read_csv("conjunto_B.csv")
def fit(d,f,p0,name):
    r=least_squares(lambda p: np.log(f(p,d.x.values,d.z.values))-np.log(d.y.values),p0)
    print(name,np.round(r.x,4),"sd",np.std(r.fun).round(4))
    return r
for n,d in (("A",A),("B",B)):
    print("==",n)
    fit(d,lambda p,x,z: p[0]*x**p[1]*np.exp(p[2]*z),[1,1.5,.05],"x^p e^kz")
    fit(d,lambda p,x,z: p[0]*x**p[1]*(z+p[2]),[1,1.5,1],"x^p (z+c)")
    fit(d,lambda p,x,z: p[0]*x**p[1]*(z**2+p[2]),[0.01,1.5,100],"x^p (z^2+c)")
    fit(d,lambda p,x,z: p[0]*x**p[1]*z**p[3]+p[2],[1,1.5,1,0.5],"x^p z^q + c")
    fit(d,lambda p,x,z: np.abs(p[0]*x**p[1]+p[2]*z**p[3]),[1,1.5,1,1],"ax^p + bz^q")
    fit(d,lambda p,x,z: np.abs(p[0]*x**p[1]*z**p[3]+p[2]*x),[1,1.5,1,1],"ax^p z^q + bx")
    fit(d,lambda p,x,z: np.abs(p[0]*x**p[1]+p[2]*x*z),[1,1.5,1],"ax^p + b xz")
    fit(d,lambda p,x,z: np.abs((p[0]*x+p[1])*(p[2]*z+p[3])),[1,1,1,1],"(ax+b)(cz+d)")
    fit(d,lambda p,x,z: np.abs(p[0]*x**p[1]*(1+p[2]*z+p[3]*z*z)),[1,1.5,.01,.001],"x^p quad z")
