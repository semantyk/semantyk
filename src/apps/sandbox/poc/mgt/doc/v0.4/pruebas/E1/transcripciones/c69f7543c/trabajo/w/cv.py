import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv')
d=pd.concat([lo,hi]); X=d.x.values; Y=d.y.values; Z=d.z.values
def Hd2(p,x): s=1j*x; return p[0]+p[1]/(1+s*np.exp(p[2]))+p[3]/(1+s*np.exp(p[4]))
def Fll(p,x): # log lor
    s=1j*x; w0=np.exp(p[2]); g=np.exp(p[5]); return np.exp(p[0]+p[1]*w0**2/(w0**2+s**2+g*s)+p[3]/(1+s*np.exp(p[4])))
def Fld2(p,x): s=1j*x; return np.exp(p[0]+p[1]/(1+s*np.exp(p[2]))+p[3]/(1+s*np.exp(p[4])))
def Fld3(p,x): s=1j*x; return np.exp(p[0]+p[1]/(1+s*np.exp(p[2]))+p[3]/(1+s*np.exp(p[4]))+p[5]/(1+s*np.exp(p[6])))
models={'d2':(Hd2,np.load('w/p_reim_debye2.npy') if False else np.array([1.1977,0.5807,-1.9177,-1.1768,-5.4327])),
 'loglor':(Fll,np.load('w/p_log_lor.npy')),'logd2':(Fld2,np.load('w/p_log_debye2.npy')),'logd3':(Fld3,np.load('w/p_log_debye3.npy'))}
for cutlo,cuthi in [(1.0,1000),(0.7,1500),(1.5,800)]:
    tr=(X<cutlo)|(X>cuthi); te=~tr
    for nm,(F,p0) in models.items():
        def res(p,m):
            h=F(p,X[m]); return np.r_[(np.log(abs(h))-np.log(Y[m]))/0.01,(np.angle(h)-Z[m])/(0.01*abs(Z[m]))]
        best=None; rng=np.random.default_rng(0)
        for t in range(15):
            q=p0*(1+0.05*rng.normal(size=len(p0))) if t else p0
            try: r=least_squares(res,q,args=(tr,),max_nfev=3000)
            except Exception: continue
            if best is None or r.cost<best.cost: best=r
        rt=res(best.x,te); print(cutlo,cuthi,nm,'train',round(2*best.cost/tr.sum()/2,2),'test chi2/pt',round(np.sum(rt**2)/te.sum()/2,2), 'n test',te.sum())
