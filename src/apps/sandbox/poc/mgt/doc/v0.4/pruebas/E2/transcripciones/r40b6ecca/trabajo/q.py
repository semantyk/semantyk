import numpy as np, pandas as pd
exec(open('m.py').read().split("res={}")[0])
m=cR>0; intra=(z[np.array([a for a,b in neg])]==z[np.array([b for a,b in neg])])
print('q_intra among random c22>0', intra[m].mean(), 'among random', intra.mean())
mN=typ=='N'; ci=(z[np.array(CU)]==z[np.array(CV)])
print('none intra',(mN&ci).sum(),'inter',(mN&~ci).sum())
# also distribution of c22 among none vs random c22>0 vs true
for nm,c in [('none',cC[mN]),('randc>0',cR[m]),('true',cP[cP>0])]:
    print(nm,np.bincount(c.astype(int),minlength=12)[:12]/len(c))
