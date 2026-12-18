import sys, json, numpy as np
from model import *
SIG=np.array([0.003,0.0035,0.004,0.0045])
def hi_pred(k,p,ra,c,vf,uf):
    U,V,_=make(k,p,ra,c,vf,uf); return np.array([W(U,V,r,key=(k,p,c,vf,uf)) for r,_ in HI])
yo=np.log([y for _,y in HI])
def fit(k,p,c,vf='gamma',uf='gamma',ra0=2.69):
    # secant on mean log residual
    r0=ra0; f0=np.mean(np.log(hi_pred(k,p,r0,c,vf,uf))-yo)
    r1=r0*(1-f0*0.4); f1=np.mean(np.log(hi_pred(k,p,r1,c,vf,uf))-yo)
    for _ in range(3):
        r2=r1-f1*(r1-r0)/(f1-f0); r0,f0=r1,f1; r1=r2
        hp=hi_pred(k,p,r1,c,vf,uf); f1=np.mean(np.log(hp)-yo)
        if abs(f1)<2e-4: break
    res=np.log(hp)-yo
    U,V,ab=make(k,p,r1,c,vf,uf)
    mid=[W(U,V,r) for r in MID]
    lo=[first_order(U,V,r) for r,_ in LO]
    return dict(k=k,p=p,c=c,vf=vf,uf=uf,ra=r1,a=ab[0],b=ab[1],res=list(res),chi2=float(((res/SIG)**2).sum()),mid=mid,lo=[list(x) for x in lo])
if __name__=='__main__':
    out=sys.argv[1]
    for spec in sys.argv[2:]:
        k,p,c,vf,uf=spec.split(',')
        r=fit(float(k),float(p),float(c),vf,uf)
        with open(out,'a') as f: f.write(json.dumps(r)+'\n')
