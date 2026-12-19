import pandas as pd, numpy as np, sys, pickle
from scipy.stats import truncnorm
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
NIT=int(sys.argv[2]) if len(sys.argv)>2 else 3000
SEAS = int(sys.argv[3]) if len(sys.argv)>3 else 1
EQSIG = int(sys.argv[4]) if len(sys.argv)>4 else 0
HIER = int(sys.argv[5]) if len(sys.argv)>5 else 0
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
sites=sorted(set(A.sitio)|set(B.sitio)); S=len(sites); si={s:i for i,s in enumerate(sites)}
M=24
# observations list: site, month idx, lab(0=A,1=B), value(log), censored flag, limit(log)
obs=[]
for s,m,v in zip(A.sitio,A.mes,A.resultado_mg_L):
    if v=='ND': obs.append((si[s],m-1,0,np.nan,1,np.log(0.01)))
    else: obs.append((si[s],m-1,0,np.log(float(v)),0,np.nan))
for s,m,v in zip(B.sitio,B.mes,B.resultado_ug_L):
    if v<=1.6+1e-9: obs.append((si[s],m-1,1,np.nan,1,np.log(0.0032)))
    else: obs.append((si[s],m-1,1,np.log(v/1000),0,np.nan))
obs=np.array(obs,dtype=float)
os_=obs[:,0].astype(int); om=obs[:,1].astype(int); ol=obs[:,2].astype(int); oy=(om>=12).astype(int)
ov=obs[:,3].copy(); oc=obs[:,4].astype(bool); olim=obs[:,5]
t=np.arange(M)
cols=[np.ones(M),(t>=12).astype(float)]
if SEAS: cols+= [np.cos(2*np.pi*t/12),np.sin(2*np.pi*t/12)]
X=np.stack(cols,1); P=X.shape[1]
# init
logf=np.array([0.93,-0.55]); sig=np.array([0.08,0.08]); rho=0.5; tau2=0.05
pv=np.array([100.0]+[0.3]*(P-1))  # prior var for coefficients (mu broad)
w0=np.zeros(P)
theta=np.full((S,M),np.log(0.01))
# crude init theta
for i in range(len(obs)):
    if not oc[i]: theta[os_[i],om[i]]=ov[i]-(logf[oy[i]] if ol[i]==1 else 0)
W=np.zeros((S,P)); W[:,0]=theta.mean(1)
def arprec(rho,tau2):
    Q=np.zeros((M,M))
    for k in range(M):
        Q[k,k]=1+rho**2 if 0<k<M-1 else 1
    for k in range(M-1): Q[k,k+1]=Q[k+1,k]=-rho
    # stationary: first/last diag 1
    return Q/(tau2*(1-0) ) if False else Q/tau2
def arprec_stat(rho,tau2):
    Q=np.diag(np.r_[1,np.full(M-2,1+rho**2),1]); 
    for k in range(M-1): Q[k,k+1]=Q[k+1,k]=-rho
    return Q/tau2   # marginal var tau2/(1-rho^2)
samples=[]
yfull=ov.copy()
burn=NIT//3
rhogrid=np.linspace(0,0.97,40)
for it in range(NIT):
    off=np.where(ol==1,logf[oy],0.0)
    mu=theta[os_,om]+off; sd=sig[ol]
    # impute censored
    c=oc
    b=(olim[c]-mu[c])/sd[c]
    yfull[c]=mu[c]+sd[c]*truncnorm.rvs(-np.inf,b,random_state=rng)
    Q=arprec_stat(rho,tau2)
    # theta per site
    prec_obs=np.zeros((S,M)); lin=np.zeros((S,M))
    np.add.at(prec_obs,(os_,om),1/sd**2)
    np.add.at(lin,(os_,om),(yfull-off)/sd**2)
    for s in range(S):
        Pm=Q+np.diag(prec_obs[s]); L=np.linalg.cholesky(Pm)
        rhs=Q@(X@W[s])+lin[s]
        mean=np.linalg.solve(Pm,rhs)
        z=rng.standard_normal(M)
        theta[s]=mean+np.linalg.solve(L.T,z)
        # W | theta
        Pw=X.T@Q@X+np.diag(1/pv); Lw=np.linalg.cholesky(Pw)
        mw=np.linalg.solve(Pw,X.T@Q@theta[s]+w0/pv)
        W[s]=mw+np.linalg.solve(Lw.T,rng.standard_normal(P))
    # hyper: prior variances for non-intercept coefs
    if HIER:
        for j in range(1,P):
            w0[j]=rng.normal(W[:,j].mean(), np.sqrt(pv[j]/S))
    D=W-w0
    pv[1]=1/rng.gamma(1+S/2,1/(0.01+(D[:,1]**2).sum()/2))
    if SEAS:
        ss=(D[:,2:]**2).sum(); n=S*(P-2); pv[2:]=1/rng.gamma(1+n/2,1/(0.01+ss/2))
    # logf
    for y in (0,1):
        k=(ol==1)&(oy==y); r=yfull[k]-theta[os_[k],om[k]]
        v=sig[1]**2/k.sum(); logf[y]=r.mean()+np.sqrt(v)*rng.standard_normal()
    # sigmas
    off=np.where(ol==1,logf[oy],0.0); res=yfull-theta[os_,om]-off
    if EQSIG:
        ssr=(res**2).sum(); s2=1/rng.gamma(1+len(res)/2,1/(1e-4+ssr/2)); sig[:]=np.sqrt(s2)
    else:
        for l in (0,1):
            r=res[ol==l]; sig[l]=np.sqrt(1/rng.gamma(1+len(r)/2,1/(1e-4+(r**2).sum()/2)))
    # rho,tau2
    E=theta-W@X.T
    # tau2 given rho
    def quad(r):
        Q1=arprec_stat(r,1.0); return np.einsum('si,ij,sj->',E,Q1,E)
    qs=np.array([quad(r) for r in rhogrid])
    n=S*M
    # integrate tau2 out approx: use current tau2 for rho
    ll=-0.5*qs/tau2 + 0.5*S*np.log(1-rhogrid**2)
    pr=np.exp(ll-ll.max()); pr/=pr.sum(); rho=rng.choice(rhogrid,p=pr)
    tau2=1/rng.gamma(1+n/2,1/(1e-3+quad(rho)/2))
    if it>=burn and it%2==0:
        samples.append(dict(w0=w0.copy(),theta=theta.copy(),logf=logf.copy(),sig=sig.copy(),rho=rho,tau2=tau2,pv=pv.copy()))
    if it%500==0: print(it,logf.round(3),sig.round(3),rho.round(2),round(tau2,4),pv.round(3),w0.round(3),flush=True)
pickle.dump(dict(samples=samples,sites=sites),open(f'samp_{sys.argv[1]}_{SEAS}_{EQSIG}_{HIER}.pkl','wb'))
