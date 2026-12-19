import pandas as pd, numpy as np, json, sys
from scipy.stats import truncnorm
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
NIT=int(sys.argv[2]) if len(sys.argv)>2 else 3000
SEAS=True
LFMODE=sys.argv[3] if len(sys.argv)>3 else 'all'
import os
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); al=pd.read_csv('alertas.csv')
sites=sorted(set(A.sitio)|set(B.sitio)); S=len(sites); sid={s:i for i,s in enumerate(sites)}
T=24; t=np.arange(1,25)
# observations arrays
oa_s=np.array([sid[s] for s in A.sitio]); oa_t=A.mes.values-1
oa_c=(A.resultado_mg_L=='ND').values
oa_y=np.where(oa_c,np.log(0.01),np.log(pd.to_numeric(A.resultado_mg_L,errors='coerce').fillna(0.01).values))
ob_s=np.array([sid[s] for s in B.sitio]); ob_t=B.mes.values-1
ob_c=(B.resultado_ug_L==1.6).values
DLB=np.log(3.2/1000)
ob_y=np.where(ob_c,DLB,np.log(B.resultado_ug_L.values/1000))
ob_yr=(ob_t>=12).astype(int)
pairedB=np.array([ (s,m) in set(zip(A.sitio,A.mes)) for s,m in zip(B.sitio,B.mes)])
H=np.column_stack([np.ones(T),np.cos(2*np.pi*t/12),np.sin(2*np.pi*t/12)]) if SEAS else np.ones((T,1))
P=H.shape[1]
def Qar(rho,tau2):
    Q=np.zeros((T,T))
    i=np.arange(T)
    Q[i,i]=1+rho**2; Q[0,0]=Q[-1,-1]=1
    Q[i[:-1],i[1:]]=-rho; Q[i[1:],i[:-1]]=-rho
    return Q/((1-rho**2)*tau2)
# init
lf=np.array([np.log(2.54),np.log(0.581)])
sA2=0.006; sB2=np.array([0.006,0.008])
rho=0.6; tau2=0.1
z=np.full((S,T),np.log(0.02))
beta=np.zeros((S,P)); beta[:,0]=np.log(0.02)
b0=np.array([np.log(0.02),-0.2,-0.2])[:P]; om=np.array([1.0,0.05,0.05])[:P]
ya=oa_y.copy(); yb=ob_y.copy()
samples=[]
def tn(mu,sd,upper):
    b=(upper-mu)/sd
    return mu+sd*truncnorm.rvs(-np.inf,b,random_state=rng)
burn=NIT//3
rhos=[];hyp=[]
for it in range(NIT):
    # 1 impute censored
    mu=z[oa_s,oa_t]; idx=oa_c
    ya[idx]=tn(mu[idx],np.sqrt(sA2),np.log(0.01))
    mu=z[ob_s,ob_t]+lf[ob_yr]; idx=ob_c
    yb[idx]=tn(mu[idx],np.sqrt(sB2[ob_yr[idx]]),DLB)
    # 2 sample z per site
    Q0=Qar(rho,tau2)
    prec=np.zeros((S,T)); rhs=np.zeros((S,T))
    np.add.at(prec,(oa_s,oa_t),1/sA2); np.add.at(rhs,(oa_s,oa_t),ya/sA2)
    w=1/sB2[ob_yr]
    np.add.at(prec,(ob_s,ob_t),w); np.add.at(rhs,(ob_s,ob_t),(yb-lf[ob_yr])*w)
    for s in range(S):
        m0=H@beta[s]
        Qp=Q0+np.diag(prec[s])
        L=np.linalg.cholesky(Qp)
        bvec=Q0@m0+rhs[s]
        mean=np.linalg.solve(Qp,bvec)
        z[s]=mean+np.linalg.solve(L.T,rng.standard_normal(T))
    # 3 beta per site
    Qb=H.T@Q0@H
    for s in range(S):
        Pm=Qb+np.diag(1/om)
        bv=H.T@Q0@z[s]+b0/om
        L=np.linalg.cholesky(Pm)
        beta[s]=np.linalg.solve(Pm,bv)+np.linalg.solve(L.T,rng.standard_normal(P))
    # 4 hyper b0, om
    for p in range(P):
        b0[p]=rng.normal(beta[:,p].mean(),np.sqrt(om[p]/S))
        ss=((beta[:,p]-b0[p])**2).sum()
        om[p]=1/rng.gamma(1+S/2,1/(0.001+ss/2))
    # 5 tau2, rho
    E=z-beta@H.T
    Q1=Qar(rho,1.0)
    ss=sum(E[s]@Q1@E[s] for s in range(S))
    tau2=1/rng.gamma(1+S*T/2,1/(0.001+ss/2))
    # rho MH
    def ll(r):
        Q=Qar(r,tau2); sign,ld=np.linalg.slogdet(Q)
        return S*0.5*ld-0.5*sum(E[s]@Q@E[s] for s in range(S))
    rp=rho+rng.normal(0,0.05)
    if 0<rp<0.99 and np.log(rng.random())<ll(rp)-ll(rho): rho=rp
    # 6 meas variances
    ra=ya-z[oa_s,oa_t]
    sA2=1/rng.gamma(2+len(ra)/2,1/(0.01+(ra**2).sum()/2))
    rb=yb-z[ob_s,ob_t]-lf[ob_yr]
    for y in (0,1):
        r=rb[ob_yr==y]
        sB2[y]=1/rng.gamma(2+len(r)/2,1/(0.01+(r**2).sum()/2))
    # 7 lf
    for y in (0,1):
        msk=ob_yr==y
        if LFMODE=='paired': msk=msk&pairedB
        r=yb[msk]-z[ob_s[msk],ob_t[msk]]
        lf[y]=rng.normal(r.mean(),np.sqrt(sB2[y]/msk.sum()))
    if it>=burn and it%2==0:
        samples.append(z.copy()); hyp.append([rho,tau2,sA2,*sB2,*np.exp(lf)])
    if it%500==0:
        print(it,np.round([rho,tau2,sA2,*sB2,*np.exp(lf)],4),np.round(b0,3),np.round(om,4),flush=True)
Z=np.array(samples);print('hyp mean',np.round(np.mean(hyp,0),4))
tag='_'.join(sys.argv[1:]);np.save('work/Z_%s.npy'%tag,Z)
