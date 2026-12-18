import pandas as pd, numpy as np, sys, json
from scipy.optimize import minimize
from scipy.stats import truncnorm
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
D='/tmp/e1/c7e85a0a3/'
A=pd.read_csv(D+'lab_A.csv'); B=pd.read_csv(D+'lab_B.csv'); Al=pd.read_csv(D+'alertas.csv')
sites=sorted(A.sitio.unique())
T=24; t=np.arange(T)
# observations: per site list of (month idx, lab 0/1, value or nan, censored flag, threshold)
obs={s:[] for s in sites}
for _,r in A.iterrows():
    if r.resultado_mg_L=='ND': obs[r.sitio].append((r.mes-1,0,np.nan,True,np.log(0.01)))
    else: obs[r.sitio].append((r.mes-1,0,np.log(float(r.resultado_mg_L)),False,None))
DLB=3.2
for _,r in B.iterrows():
    if r.resultado_ug_L==1.6: obs[r.sitio].append((r.mes-1,1,np.nan,True,np.log(DLB/1000)))
    else: obs[r.sitio].append((r.mes-1,1,np.log(r.resultado_ug_L/1000),False,None))
S={}
for s in sites:
    o=obs[s]
    S[s]=dict(m=np.array([a[0] for a in o]),lab=np.array([a[1] for a in o]),
              y=np.array([a[2] for a in o]),cen=np.array([a[3] for a in o]),
              thr=np.array([a[4] if a[4] is not None else np.inf for a in o]))
    S[s]['yr']=(S[s]['m']>=12).astype(int)
# theta: logsA, logsB, lk1, lk2, log sp, log lp, log tau, atanh rho
m0,v0=-3.7,1.5**2
def K_of(th):
    sp,lp,tau,rho=np.exp(th[3]),np.exp(th[4]),np.exp(th[5]),np.tanh(th[6])
    dd=np.abs(t[:,None]-t[None,:])
    Kp=sp**2*np.exp(-2*np.sin(np.pi*dd/12)**2/lp**2)
    Ka=tau**2*rho**dd
    return Kp+Ka+1e-8*np.eye(T)
def offs(th,d):
    lk=np.array([th[7],th[8]])
    return np.where(d['lab']==1,lk[d['yr']],0.0)
def sig(th,d): return np.where(d['lab']==1,np.exp(th[1]),np.exp(th[0]))
def negll(th,Y):
    K=K_of(th); tot=0
    for s in sites:
        d=S[s]; H=d['m']; y=Y[s]
        C=K[np.ix_(H,H)]+v0+np.diag(sig(th,d)**2)
        r=y-offs(th,d)-m0
        try: L=np.linalg.cholesky(C)
        except: return 1e10
        z=np.linalg.solve(L,r)
        tot+=0.5*z@z+np.log(np.diag(L)).sum()
    return tot
def pack(th): return np.array([th[0],th[1],th[3],th[4],th[5],th[6],th[7],th[8]])
# initial
th=np.array([np.log(0.08),np.log(0.08),0,np.log(0.3),np.log(0.7),np.log(0.3),np.arctanh(0.7),np.log(2.55),np.log(0.58)])
# augmented Y init
Y={}
for s in sites:
    d=S[s]; y=d['y'].copy(); y[d['cen']]=d['thr'][d['cen']]-0.5; Y[s]=y
X={s:np.full(T,-3.7) for s in sites}
def gibbs_sweep(th,Y,X):
    K=K_of(th); Ki=np.linalg.inv(K)
    for s in sites:
        d=S[s]; H=d['m']; sg=sig(th,d); off=offs(th,d)
        # sample mu|x
        one=np.ones(T); pm=one@Ki@one+1/v0
        mu=rng.normal((one@Ki@X[s]+m0/v0)/pm, 1/np.sqrt(pm))
        # x | y, mu
        P=Ki.copy(); b=Ki@(mu*one)
        np.add.at(P,(H,H),1/sg**2); np.add.at(b,H,(Y[s]-off)/sg**2)
        L=np.linalg.cholesky(P)
        mean=np.linalg.solve(P,b)
        X[s]=mean+np.linalg.solve(L.T,rng.standard_normal(T))
        # censored y
        c=d['cen']
        if c.any():
            mu_y=X[s][H[c]]+off[c]; ub=(d['thr'][c]-mu_y)/sg[c]
            Y[s][c]=mu_y+sg[c]*truncnorm.rvs(-np.inf,ub,random_state=rng)
    return X,Y
FIXA=float(sys.argv[2]) if len(sys.argv)>2 else None
def full(p):
    a=np.log(FIXA) if FIXA else p[0]
    return np.array([a,p[1],0,p[2],p[3],p[4],p[5],p[6],p[7]])
hist=[]
for it in range(30):
    for _ in range(5): X,Y=gibbs_sweep(th,Y,X)
    res=minimize(lambda p: negll(full(p),Y), pack(th), method='Nelder-Mead',options=dict(maxiter=600,xatol=1e-3,fatol=1e-3))
    th=full(res.x); hist.append(th.copy())
    if it%5==0: print(it,np.round([np.exp(th[0]),np.exp(th[1]),np.exp(th[3]),np.exp(th[4]),np.exp(th[5]),np.tanh(th[6]),np.exp(th[7]),np.exp(th[8])],3),round(res.fun,2),flush=True)
th=np.mean(hist[-20:],axis=0)
print('final',np.round([np.exp(th[0]),np.exp(th[1]),np.exp(th[3]),np.exp(th[4]),np.exp(th[5]),np.tanh(th[6]),np.exp(th[7]),np.exp(th[8])],4))
tag=sys.argv[3] if len(sys.argv)>3 else 'x'
np.save(D+'w/theta_'+tag+'.npy',th)
# posterior sampling
NS=3000; samp={s:np.zeros((NS,T)) for s in sites}
for _ in range(200): X,Y=gibbs_sweep(th,Y,X)
for i in range(NS):
    X,Y=gibbs_sweep(th,Y,X)
    for s in sites: samp[s][i]=X[s]
np.savez(D+'w/samp_'+tag+'.npz',**samp)
