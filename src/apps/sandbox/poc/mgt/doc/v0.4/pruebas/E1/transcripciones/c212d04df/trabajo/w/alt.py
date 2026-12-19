import numpy as np,pandas as pd
from scipy.optimize import least_squares
D='/tmp/e1/c212d04df/'
lo=pd.read_csv(D+'regimen_bajo.csv');hi=pd.read_csv(D+'regimen_alto.csv');z=pd.read_csv(D+'zona_x.csv')
x=np.r_[lo.x,hi.x];y=np.r_[lo.y,hi.y];lx=np.log(x);ly=np.log(y);zx=np.log(z.x.values)
def gen(p,lx):
    lA,a,lB,b,ln=p; n=np.exp(ln)
    return np.logaddexp(n*(lA-a*lx),n*(lB-b*lx))/n
pg=np.load(D+'w/best.npy')
# residual binned
res=ly-gen(pg,lx); o=np.argsort(lx)
for k in range(0,len(x),8): print(round(np.exp(lx[o][k]),4), round(res[o][k:k+8].mean()*100,3))
# model 2: three-term additive
def add3(p,l): return np.logaddexp(np.logaddexp(p[0]-p[1]*l,p[2]-p[3]*l),p[4]-p[5]*l)
best=None
for c0 in [0.3,1.0,1.2,2.5]:
  for s in [1]:
    try: r=least_squares(lambda p: add3(p,lx)-ly,[1,1.75,1.8,0.68,0,c0])
    except: continue
    if best is None or r.cost<best.cost: best=r
print('add3',best.x,np.std(best.fun)); p3=best.x
# model 3: difference A x^-a - C x^-c on low  + B x^-b ... skip; model: hyperbolic in log: ly = c0 + m*l + s*sqrt((l-l0)^2+w^2)
def hyp(p,l): c0,m,s,l0,w=p; return c0+m*l+s*np.sqrt((l-l0)**2+w**2)
best=None
for l0 in [-3,-2,-1,0]:
  for w in [0.5,1,2,3]:
    r=least_squares(lambda p: hyp(p,lx)-ly,[2,-1.2,0.5,l0,w])
    if best is None or r.cost<best.cost: best=r
print('hyp',best.x,np.std(best.fun)); ph=best.x
# model 4: tanh-type slope: slope(l) = -(a+b)/2 - (a-b)/2*tanh((l-l0)/w) -> integrate: ly = c - (a+b)/2 l - (a-b)/2 * w*log cosh((l-l0)/w)
def tanhm(p,l): c,a,b,l0,w=p; u=(l-l0)/w; return c-(a+b)/2*l-(a-b)/2*w*(np.logaddexp(u,-u)-np.log(2))
best=None
for l0 in [-3,-2,-1,0]:
  for w in [0.5,1,2,3]:
    r=least_squares(lambda p: tanhm(p,lx)-ly,[2,1.7,0.7,l0,w])
    if best is None or r.cost<best.cost: best=r
print('tanh',best.x,np.std(best.fun)); pt=best.x
P=np.c_[np.exp(gen(pg,zx)),np.exp(add3(p3,zx)),np.exp(hyp(ph,zx)),np.exp(tanhm(pt,zx))]
print(np.c_[z.x,P]); print('rel spread vs gen', np.abs(P/P[:,:1]-1).mean(0))
