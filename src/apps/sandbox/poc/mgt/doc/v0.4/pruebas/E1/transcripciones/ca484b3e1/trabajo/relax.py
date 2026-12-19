import numpy as np, sys, pickle
from scipy.optimize import minimize
sys.path.insert(0,'/tmp/e1/ca484b3e1')
from sq import *
f=sys.argv[1]; idx=int(sys.argv[2]); s0=float(sys.argv[3]); outf=sys.argv[4]
out=pickle.load(open(f,'rb')); z=out[idx][1]
lo,hi=s0,4.72
def feas(s):
    z2=minimize(eg,z.copy(),args=(s,0),jac=True,method='L-BFGS-B',options={'maxiter':8000,'ftol':1e-16,'gtol':1e-15}).x
    return energy(z2,s)<1e-20, z2
ok,zh=feas(hi)
for _ in range(14):
    mid=(lo+hi)/2; ok,z2=feas(mid)
    if ok: hi=mid; zh=z2
    else: lo=mid
print(f,idx,hi,check(zh)[:2])
pickle.dump(zh,open(outf,'wb'))
