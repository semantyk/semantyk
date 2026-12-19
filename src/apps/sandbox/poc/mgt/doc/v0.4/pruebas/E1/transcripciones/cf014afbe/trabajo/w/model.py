import numpy as np
def gens(kU,p,a,c,fam='gamma',c2=None):
    b=(1-(1-p)*a)/p; c2=c if c2 is None else c2
    def gU(r,n): return r.gamma(kU,1/kU,n)
    def gV(r,n):
        hi=r.random(n)<p
        m=np.where(hi,b,a); cc=np.where(hi,c2,c)
        if fam=='gamma':
            k=1/cc**2; return r.gamma(k,1.0)/k*m
        else:
            s=np.sqrt(np.log(1+cc*cc)); return m*np.exp(s*r.standard_normal(n)-s*s/2)
    return gU,gV
