import numpy as np, pandas as pd
from scipy import stats, optimize
v=pd.read_csv('../muestra_v.csv').v.values
def comp(m,c,fam):
    if fam=='ln': s=np.sqrt(np.log(1+c*c)); return stats.lognorm(s,scale=m/np.sqrt(1+c*c))
    if fam=='gm': k=1/c**2; return stats.gamma(k,scale=m/k)
    return stats.norm(m,c*m)
for fam in ['ln','gm','no']:
    def nll(t):
        mlo,mhi,c1,c2=t; p=(1-mlo)/(mhi-mlo)
        if not (0<p<1) or c1<=0 or c2<=0: return 1e9
        return -np.log((1-p)*comp(mlo,c1,fam).pdf(v)+p*comp(mhi,c2,fam).pdf(v)).sum()
    r=optimize.minimize(nll,[0.76,2.07,0.06,0.06],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-9,maxiter=20000))
    mlo,mhi,c1,c2=r.x; p=(1-mlo)/(mhi-mlo)
    # profile p
    print(fam,r.x,p,-r.fun)
    # unconstrained
    def nll2(t):
        p,mlo,mhi,c1,c2=t
        if not (0<p<1) or c1<=0 or c2<=0: return 1e9
        return -np.log((1-p)*comp(mlo,c1,fam).pdf(v)+p*comp(mhi,c2,fam).pdf(v)).sum()
    r2=optimize.minimize(nll2,[0.21,0.76,2.07,0.06,0.06],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-9,maxiter=20000))
    print('  unc',r2.x,-r2.fun,'LR',2*(r.fun-r2.fun))
