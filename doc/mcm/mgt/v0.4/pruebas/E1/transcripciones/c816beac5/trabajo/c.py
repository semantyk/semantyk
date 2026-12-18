import numpy as np,pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv');hi=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
d=pd.concat([lo,hi]);lx=np.log(d.x.values);ly=np.log(d.y.values);zx=np.log(z.x.values)
def gen(p,lx):
    lA,a,lB,b,ln=p; n=np.exp(ln)
    return np.logaddexp(n*(lA-a*lx),n*(lB-b*lx))/n
def three(p,lx):
    lA,a,lB,b,lC,c=p
    return np.logaddexp(np.logaddexp(lA-a*lx,lB-b*lx),lC-c*lx)
def logistic(p,lx):
    lA,a,lB,b,m,w=p
    f=1/(1+np.exp((lx-m)/w))
    return f*(lA-a*lx)+(1-f)*(lB-b*lx)
def tanhsmooth(p,lx):
    # broken power law with exponential-type? use erf blend in log slope
    from scipy.special import erf
    lA,a,lB,b,m,w=p
    # slope transitions from -a to -b via erf; integrate: y = lA - a lx + (a-b)*integral of (1+erf)/2
    u=(lx-m)/w
    from scipy.special import erf
    I=w*(u*(1+erf(u))/2+np.exp(-u*u)/(2*np.sqrt(np.pi)))
    return lA-a*lx+(a-b)*I
models={'gen':(gen,[0.96,1.75,1.83,0.68,-0.87]),'three':(three,[1.9,1.65,2.5,0.8,0,1.2]),
 'logistic':(logistic,[1.0,1.7,2.0,0.7,-2,1]),'erf':(tanhsmooth,[1.0,1.7,0,0.7,-2,1])}
out={}
for k,(f,p0) in models.items():
    best=None
    rng=np.random.default_rng(0)
    for t in range(60):
        pp=np.array(p0)+rng.normal(0,0.5,len(p0))*(t>0)
        try: r=least_squares(lambda p:f(p,lx)-ly,pp)
        except Exception: continue
        if np.all(np.isfinite(r.fun)) and (best is None or r.cost<best.cost): best=r
    res=best.fun
    out[k]=np.exp(f(best.x,zx))
    # binned residuals
    print(k,np.round(best.x,3),'rms %.4f'%res.std(),'chi2',(res**2).sum()/0.005**2, 'n',len(res))
for k in out: print(k,np.round(out[k],2))
import itertools
ks=list(out)
for a,b in itertools.combinations(ks,2): print(a,b,np.mean(np.abs(out[a]/out[b]-1)))
print('--- holdout test: drop lo x>0.03 and hi x<6')
mask=~(((d.x.values>0.03)&(d.x.values<1))|((d.x.values<6)&(d.x.values>1)))
for k,(f,p0) in list(models.items())+[('add',(lambda p,lx: np.logaddexp(p[0]-p[1]*lx,p[2]-p[3]*lx),[1.9,1.6,2.6,0.8]))]:
    best=None;rng=np.random.default_rng(1)
    for t in range(60):
        pp=np.array(p0)+rng.normal(0,0.5,len(p0))*(t>0)
        try:r=least_squares(lambda p:f(p,lx[mask])-ly[mask],pp)
        except Exception:continue
        if np.all(np.isfinite(r.fun)) and (best is None or r.cost<best.cost):best=r
    e=f(best.x,lx[~mask])-ly[~mask]
    print(k,'heldout mean|err| %.4f'%np.mean(np.abs(e)),'train rms %.4f'%best.fun.std())
ens=np.exp(np.mean([np.log(out[k]) for k in out],axis=0))
pd.DataFrame({'x':z.x.values,'y':ens}).to_csv('resp.csv',index=False,float_format='%.6g')
