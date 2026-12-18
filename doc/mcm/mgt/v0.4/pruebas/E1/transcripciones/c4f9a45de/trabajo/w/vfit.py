import numpy as np, pandas as pd
from scipy import stats, optimize
v=pd.read_csv('../muestra_v.csv').v.values
def nll(th, fam, constrain):
    if constrain:
        lp, la, lc1, lc2 = th
        p=1/(1+np.exp(-lp)); a=np.exp(la)
        if p*a>=1: return 1e9
        b=(1-p*a)/(1-p)
    else:
        lp, la, lb, lc1, lc2 = th; p=1/(1+np.exp(-lp)); a=np.exp(la); b=np.exp(lb)
    c1,c2=np.exp(lc1),np.exp(lc2)
    if fam=='gamma':
        f=p*stats.gamma.pdf(v,1/c1**2,scale=a*c1**2)+(1-p)*stats.gamma.pdf(v,1/c2**2,scale=b*c2**2)
    elif fam=='lognorm':
        s1=np.sqrt(np.log(1+c1**2)); s2=np.sqrt(np.log(1+c2**2))
        f=p*stats.lognorm.pdf(v,s1,scale=a*np.exp(-s1**2/2))+(1-p)*stats.lognorm.pdf(v,s2,scale=b*np.exp(-s2**2/2))
    elif fam=='norm':
        f=p*stats.norm.pdf(v,a,a*c1)+(1-p)*stats.norm.pdf(v,b,b*c2)
    return -np.log(f).sum()
for fam in ['gamma','lognorm','norm']:
  for con in [False,True]:
    x0=[1.4,np.log(0.76),np.log(2.07),np.log(0.06),np.log(0.06)] if not con else [1.4,np.log(0.76),np.log(0.06),np.log(0.06)]
    r=optimize.minimize(nll,x0,args=(fam,con),method='Nelder-Mead',options={'maxiter':5000,'xatol':1e-8,'fatol':1e-9})
    th=r.x; p=1/(1+np.exp(-th[0])); a=np.exp(th[1])
    b=np.exp(th[2]) if not con else (1-p*a)/(1-p)
    c=np.exp(th[-2:])
    print(fam,con,round(r.fun,3),'p',round(p,4),'a',round(a,4),'b',round(b,4),'c',np.round(c,4),'mean',p*a+(1-p)*b)
