import numpy as np, sys, pickle
from scipy.optimize import minimize
sys.path.insert(0,'/tmp/e1/ca484b3e1')
from sq import *
def f(v,mu):
    z=v[:-1]; s=v[-1]
    E,g=eg(z,s,0)
    x,y,t=unpack(z)
    c=np.cos(t);sn=np.sin(t); e=0.5*(np.abs(c)+np.abs(sn))
    dEs=np.sum(2*np.minimum(0,s-x-e)+2*np.minimum(0,s-y-e))
    return s+mu*E, np.r_[mu*g, 1+mu*dEs]
def fix(z):
    # scale centers about centroid until no overlap
    x,y,t=unpack(z)
    lo,hi=1.0,1.01
    def ok(k):
        zz=np.concatenate([x*k,y*k,t]); return check(zz)[1]<=-1e-12
    if ok(1.0): return z
    for _ in range(60):
        m=(lo+hi)/2
        if ok(m): hi=m
        else: lo=m
    return np.concatenate([x*hi,y*hi,t])
def run(z,s=None,mus=(1e2,1e3,1e4,1e5,1e6,1e7,1e8,1e9,1e10)):
    if s is None: s=check(z)[0]
    v=np.r_[z,s]
    for mu in mus:
        v=minimize(f,v,args=(mu,),jac=True,method='L-BFGS-B',options={'maxiter':int(sys.argv[9]) if False else 20000,'ftol':1e-17,'gtol':1e-14}).x
    z=fix(v[:-1])
    return z,check(z)
if __name__=="__main__":
    z=pickle.load(open(sys.argv[1],'rb'))
    z,(s,w,mn)=run(z)
    print(sys.argv[1],s,w)
    pickle.dump(z,open(sys.argv[2],'wb'))
