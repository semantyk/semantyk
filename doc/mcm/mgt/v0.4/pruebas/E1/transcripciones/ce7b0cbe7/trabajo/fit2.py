import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv')
X=np.r_[lo.x,hi.x]; Y=np.r_[lo.y,hi.y]; lx=np.log(X); ly=np.log(Y)
def m_sum(p,lx):
    lA,a,lB,b=p; return np.logaddexp(lA-a*lx, lB-b*lx)
def m_gm(p,lx):
    lA,a,lB,b,ln=p; n=np.exp(ln)
    return np.logaddexp(n*(lA-a*lx), n*(lB-b*lx))/n
def m_gm2(p,lx):  # n can be negative
    lA,a,lB,b,n=p
    return np.logaddexp(n*(lA-a*lx), n*(lB-b*lx))/n
def m_sum3(p,lx):
    lA,a,lB,b,lC,c=p
    return np.logaddexp(np.logaddexp(lA-a*lx, lB-b*lx), lC-c*lx)
res={}
def fit(name,f,p0,mask=None):
    m=np.ones(len(lx),bool) if mask is None else mask
    best=None
    rng=np.random.default_rng(0)
    for t in range(200):
        p=np.array(p0)+rng.normal(0,1,len(p0))*np.array([2,0.5,2,0.5]+[1]*(len(p0)-4))
        try:
            r=least_squares(lambda q:f(q,lx[m])-ly[m],p,method='lm',max_nfev=20000)
        except Exception: continue
        if not np.all(np.isfinite(r.fun)): continue
        if best is None or r.cost<best.cost: best=r
    rr=f(best.x,lx)-ly
    print(name, np.round(best.x,4),'rms all',rr.std(),'lo',rr[:40].std(),'hi',rr[40:].std())
    return best.x
ps=fit('sum',m_sum,[2,1.6,3,0.8])
pg=fit('gm2',m_gm2,[2,1.6,3,0.8,1])
p3=fit('sum3',m_sum3,[2,1.7,3,1,3,0.5])
z=pd.read_csv('zona_x.csv').x.values; lz=np.log(z)
yg=np.exp(m_gm2(pg,lz)); y3=np.exp(m_sum3(p3,lz)); ys=np.exp(m_sum(ps,lz))
for zi,a,b,c in zip(z,yg,y3,ys): print(f'{zi:.4g} gm {a:.5g} s3 {b:.5g} diff {100*(b/a-1):.2f}% sum {100*(c/a-1):.2f}%')
# fixed n scan
for n in [0.25,1/3,0.4,0.5,2/3]:
    f=lambda q,lx: m_gm2(list(q)+[n],lx)
    r=least_squares(lambda q:f(q,lx)-ly,pg[:4],method='lm')
    print('n',n,np.round(r.x,4),'rms',(f(r.x,lx)-ly).std())
# runs of residual sign
rr=m_gm2(pg,lx)-ly
print('signs gm', ''.join('+' if v>0 else '-' for v in rr))
rr=m_sum3(p3,lx)-ly
print('signs s3', ''.join('+' if v>0 else '-' for v in rr))
def m_sumc(p,lx):
    lA,a,lB,b,lC=p; return np.logaddexp(np.logaddexp(lA-a*lx, lB-b*lx), lC+0*lx)
pc=fit('sum+const',m_sumc,[2,1.6,3,0.8,-2])
yc=np.exp(m_sumc(pc,lz))
print('sumc vs gm %', np.round(100*(yc/yg-1),2))
# bootstrap gm2
rng=np.random.default_rng(1); B=[]
for t in range(200):
    i=rng.integers(0,80,80)
    r=least_squares(lambda q:m_gm2(q,lx[i])-ly[i],pg,method='lm')
    B.append(np.exp(m_gm2(r.x,lz)))
B=np.array(B); print('boot rel sd %',np.round(100*B.std(0)/yg,2))
ens=np.sqrt(yg*y3)
pd.DataFrame({'x':z,'y':ens}).to_csv('resp.csv',index=False,float_format='%.6g')
