import numpy as np, pandas as pd, json
exec(open('work/a.py').read().split('for t in [0,1]:')[0])
from scipy.special import expit
X=np.array([[1,a=='media',a=='mayor',s=='grave'] for a,s in S],float)
Pm=np.eye(6)-X@np.linalg.pinv(X)
rng=np.random.default_rng(1)
W={P:np.array([pop[(pop.poblacion==P)&(pop.edad==a)&(pop.severidad==s)].proporcion.iloc[0] for a,s in S]) for P in sorted(pop.poblacion.unique())}
def run(t,tau_scale,nit=200000):
    A,b=sys(t)
    def lp(th):
        z=th[:6]; lt=th[6]; tau=np.exp(lt)
        p=expit(z); m=A@p; v=A@(p*(1-p))
        ll=-0.5*np.sum((m-b)**2/v)-0.5*np.sum(np.log(v))
        r=Pm@z
        lpr=-0.5*(r@r)/tau**2-2*np.log(tau)  # rank 2 residual
        lpr+=-0.5*(tau/tau_scale)**2+lt   # half-normal on tau, jacobian
        return ll+lpr
    th=np.r_[np.log(np.array([.57,.31,.5,.25,.29,.07])/(1-np.array([.57,.31,.5,.25,.29,.07]))),np.log(.3)]
    cur=lp(th); samp=[]; step=np.r_[np.full(6,0.05),0.3]; acc=0
    for i in range(nit):
        prop=th+step*rng.standard_normal(7)
        lq=lp(prop)
        if np.log(rng.random())<lq-cur: th,cur=prop,lq; acc+=1
        if i>20000 and i%20==0: samp.append(expit(th[:6]))
    print('acc',acc/nit)
    return np.array(samp)
import sys as S2
ts=float(S2.argv[1])
s0=run(0,ts); s1=run(1,ts)
n=min(len(s0),len(s1)); D=s1[:n]-s0[:n]
print('p0 mean',np.round(s0.mean(0),3),'sd',np.round(s0.std(0),3))
print('p1 mean',np.round(s1.mean(0),3),'sd',np.round(s1.std(0),3))
res={P:(float((D@w).mean()),float((D@w).std())) for P,w in W.items()}
for P,(m,sd) in res.items(): print(P,round(m,4),round(sd,4))
json.dump(res,open(f'work/post_{ts}.json','w'))
