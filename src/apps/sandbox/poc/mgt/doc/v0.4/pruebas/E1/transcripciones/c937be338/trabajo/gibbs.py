import pandas as pd, numpy as np, sys, json
from scipy.stats import truncnorm
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
NIT=int(sys.argv[2]) if len(sys.argv)>2 else 3000
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); al=pd.read_csv('alertas.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
sites=[f"S{i:02d}" for i in range(1,31)]; S=30; T=24
si={s:i for i,s in enumerate(sites)}
# obs arrays
hasA=np.zeros((S,T),bool); cenA=np.zeros((S,T),bool); yA=np.zeros((S,T))
hasB=np.zeros((S,T),bool); cenB=np.zeros((S,T),bool); yB=np.zeros((S,T))
LA=np.log(0.01); LB=np.log(0.0032)
for r in A.itertuples():
    i,t=si[r.sitio],r.mes-1; hasA[i,t]=True
    if np.isnan(r.a): cenA[i,t]=True; yA[i,t]=LA-0.3
    else: yA[i,t]=np.log(r.a)
for r in B.itertuples():
    i,t=si[r.sitio],r.mes-1; hasB[i,t]=True
    if r.resultado_ug_L<=1.6+1e-9: cenB[i,t]=True; yB[i,t]=LB-0.3
    else: yB[i,t]=np.log(r.resultado_ug_L/1000)
yr=(np.arange(T)>=12).astype(int)
sA=0.08; sBy=np.array([0.08,0.10]); sB=sBy[yr]
lk=np.array([0.93,-0.54])
tt=np.arange(1,T+1)
F=np.c_[np.ones(T), np.where(yr==1,0.5,-0.5), np.sin(2*np.pi*tt/12), np.cos(2*np.pi*tt/12)]
# init x
x=np.full((S,T),np.log(0.01))
for i in range(S):
    v=[]
    for t in range(T):
        o=[]
        if hasA[i,t]: o.append(yA[i,t])
        if hasB[i,t]: o.append(yB[i,t]-lk[yr[t]])
        x[i,t]=np.mean(o) if o else np.nan
    m=np.nanmean(x[i]); x[i]=np.where(np.isnan(x[i]),m,x[i])
beta=np.zeros((S,4)); beta[:,0]=x.mean(1)
M=-4.5; c0=np.zeros(2); Vm=1.0; Vd=0.1; Vc=0.1
rho=0.5; tau=0.3
def Sig(rho,tau):
    d=np.abs(np.subtract.outer(np.arange(T),np.arange(T)))
    return tau**2*rho**d
def loglik_ar(E,rho,tau):
    Sg=Sig(rho,tau); L=np.linalg.cholesky(Sg); 
    z=np.linalg.solve(L,E.T)
    return -0.5*np.sum(z**2)-E.shape[0]*np.sum(np.log(np.diag(L)))
def ig(a,b): return 1/rng.gamma(a,1/b)
def rtn_upper(mu,sd,ub):
    b=(ub-mu)/sd
    return mu+sd*truncnorm.rvs(-np.inf,b,random_state=rng)
keep=[]; 
for it in range(NIT):
    # augment censored
    mu=x[cenA]; yA[cenA]=mu+sA*truncnorm.rvs(-np.inf,(LA-mu)/sA,random_state=rng)
    mub=(x+lk[yr][None,:])[cenB]; sdb=np.broadcast_to(sB,(S,T))[cenB]
    yB[cenB]=mub+sdb*truncnorm.rvs(-np.inf,(LB-mub)/sdb,random_state=rng)
    # x | ...
    Sg=Sig(rho,tau); P=np.linalg.inv(Sg)
    for i in range(S):
        prec=P.copy(); rhs=P@(F@beta[i])
        wA=hasA[i]/sA**2; wB=hasB[i]/sB**2
        prec[np.diag_indices(T)]+=wA+wB
        rhs+=wA*yA[i]+wB*(yB[i]-lk[yr])
        L=np.linalg.cholesky(prec)
        mu=np.linalg.solve(prec,rhs)
        x[i]=mu+np.linalg.solve(L.T,rng.standard_normal(T))
    # lk | ...
    for y in [0,1]:
        msk=hasB&(yr[None,:]==y)
        r=(yB-x)[msk]; lk[y]=r.mean()+sBy[y]/np.sqrt(msk.sum())*rng.standard_normal()
    # beta | x
    pm=np.array([M,0,c0[0],c0[1]]); pv=np.array([Vm,Vd,Vc,Vc])
    Pb=F.T@P@F+np.diag(1/pv)
    Lb=np.linalg.cholesky(Pb)
    for i in range(S):
        rhs=F.T@P@x[i]+pm/pv
        mu=np.linalg.solve(Pb,rhs)
        beta[i]=mu+np.linalg.solve(Lb.T,rng.standard_normal(4))
    # hyper
    M=beta[:,0].mean()+np.sqrt(Vm/S)*rng.standard_normal()
    c0=beta[:,2:].mean(0)+np.sqrt(Vc/S)*rng.standard_normal(2)
    Vm=ig(1+S/2,0.1+0.5*np.sum((beta[:,0]-M)**2))
    Vd=ig(1+S/2,0.01+0.5*np.sum(beta[:,1]**2))
    Vc=ig(1+S,0.01+0.5*np.sum((beta[:,2:]-c0)**2))
    # rho,tau MH
    E=x-beta@F.T
    cur=loglik_ar(E,rho,tau)
    for _ in range(3):
        r2=rho+0.05*rng.standard_normal(); t2=tau*np.exp(0.05*rng.standard_normal())
        if -0.95<r2<0.98:
            new=loglik_ar(E,r2,t2)
            if np.log(rng.random())<new-cur+np.log(t2/tau)*0: rho,tau,cur=r2,t2,new
    if it>=800 and it%2==0:
        keep.append(x.copy())
    if it%250==0 and keep: np.save(f'samp_{sys.argv[1]}.npy',np.array(keep))
    if it%200==0: print(it,round(rho,3),round(tau,3),np.round(lk,3),round(M,2),np.round(c0,2),round(Vm,2),round(Vd,3),round(Vc,3),flush=True)
np.save(f'samp_{sys.argv[1] if len(sys.argv)>1 else 0}.npy',np.array(keep))
