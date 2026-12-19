import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.special import erf
lo=pd.read_csv('regimen_bajo.csv');hi=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
x=np.r_[lo.x,hi.x];y=np.r_[lo.y,hi.y];L=np.log(x);ly=np.log(y);Lz=np.log(z.x.values)
def softmax(p,L):
    lA,a,lB,b,ln=p;n=np.exp(ln);return np.logaddexp(n*(lA-a*L),n*(lB-b*L))/n
# slope models: integrate slope s(L) = -a + (a-b) F((L-L0)/w)
from scipy.integrate import cumulative_trapezoid
def slope_model(F):
    def m(p,L):
        c0,a,b,L0,lw=p;w=np.exp(lw)
        g=np.linspace(-12,8,4001);s=-a+(a-b)*F((g-L0)/w)
        I=np.r_[0,cumulative_trapezoid(s,g)]
        return c0+np.interp(L,g,I)
    return m
erfm=slope_model(lambda u:0.5*(1+erf(u)))
logm=slope_model(lambda u:1/(1+np.exp(-u)))
atanm=slope_model(lambda u:0.5+np.arctan(u)/np.pi)
algm=slope_model(lambda u:0.5*(1+u/np.sqrt(1+u*u)))
def add3(p,L):
    return np.log(np.exp(p[0]-p[1]*L)+np.exp(p[2]-p[3]*L)+np.exp(p[4]-p[5]*L))
res={}
def fit(name,m,inits):
    best=None
    for i in inits:
        try:r=least_squares(lambda p:m(p,L)-ly,i)
        except Exception as e: continue
        if best is None or r.cost<best.cost:best=r
    k=len(best.x);rms=np.sqrt(2*best.cost/(len(L)-k))
    pz=np.exp(m(best.x,Lz));res[name]=pz
    print(name,np.round(best.x,4),'rms%',round(rms*100,4),'AIC',round(len(L)*np.log(2*best.cost/len(L))+2*k,2))
    return best
fit('softmax',softmax,[[0.96,1.75,1.83,0.68,l] for l in np.linspace(-2,1,7)])
for nm,m in[('erf',erfm),('logistic',logm),('atan',atanm),('alg',algm)]:
    fit(nm,m,[[c,1.75,0.68,L0,lw] for c in [0,2,4] for L0 in [-3,-2,-1,0,1] for lw in [-1,0,1,2]])
fit('add3',add3,[[0.5,1.7,2.0,0.7,1.0,1.1],[1,1.8,1.8,0.6,-0.5,1.2],[1.5,1.65,2.5,0.78,0,2.5]])
print(pd.DataFrame(res,index=z.x).round(3))
df=pd.DataFrame(res);print('rel spread vs softmax');print((df.div(df.softmax,axis=0)-1).abs().mean())
pd.DataFrame(res,index=z.x).to_csv('w/preds.csv')
