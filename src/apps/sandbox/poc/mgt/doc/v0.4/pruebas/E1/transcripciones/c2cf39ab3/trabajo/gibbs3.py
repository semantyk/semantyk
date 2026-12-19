import pandas as pd, numpy as np, json, sys
from scipy.stats import truncnorm, norm
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
NIT=int(sys.argv[2]) if len(sys.argv)>2 else 3000
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); AL=pd.read_csv('alertas.csv')
sites=sorted(set(A.sitio)|set(B.sitio)); S=len(sites); T=24; si={s:i for i,s in enumerate(sites)}
yr=(np.arange(T)>=12).astype(int)
# obs arrays
aval=np.full((S,T),np.nan); acen=np.zeros((S,T),bool); ahas=np.zeros((S,T),bool)
for r in A.itertuples():
    i=si[r.sitio];t=r.mes-1;ahas[i,t]=True
    if r.resultado_mg_L=='ND': acen[i,t]=True
    else: aval[i,t]=np.log(float(r.resultado_mg_L))
bval=np.full((S,T),np.nan); bcen=np.zeros((S,T),bool); bhas=np.zeros((S,T),bool)
for r in B.itertuples():
    i=si[r.sitio];t=r.mes-1;bhas[i,t]=True
    if r.resultado_ug_L==1.6: bcen[i,t]=True
    else: bval[i,t]=np.log(r.resultado_ug_L/1000)
LA=np.log(0.01); LB=np.log(3.2/1000)
# init
beta=np.array([0.93,-0.54]); sA=0.08; sB=0.08; phi=0.6; su=0.5
x=np.full((S,T),np.log(0.01))
for i in range(S):
    for t in range(T):
        if ahas[i,t] and not acen[i,t]: x[i,t]=aval[i,t]
        elif bhas[i,t] and not bcen[i,t]: x[i,t]=bval[i,t]-beta[yr[t]]
        elif bhas[i,t] or ahas[i,t]: x[i,t]=np.log(0.002)
m=np.zeros((S,2))
for i in range(S):
    for y in range(2): m[i,y]=x[i,yr==y].mean()
d=0.0; tau=0.3; g=np.zeros(12); mon=np.arange(T)%12; cs=np.zeros((S,2)); om=0.1; hh=np.stack([np.cos(2*np.pi*np.arange(T)/12),np.sin(2*np.pi*np.arange(T)/12)],1)
def tn(mu,sd,upper):
    b=(upper-mu)/sd
    return mu+sd*truncnorm.rvs(-np.inf,b,random_state=rng,size=np.shape(mu))
idx=np.arange(T)
keep=[]; 
for it in range(NIT):
    # augment censored obs
    ya=aval.copy(); yb=bval.copy()
    if acen.any(): ya[acen]=tn(x[acen],sA,LA)
    mub=x+beta[yr][None,:]
    if bcen.any(): yb[bcen]=tn(mub[bcen],sB,LB)
    # sample x per site
    R=phi**np.abs(idx[:,None]-idx[None,:])*su**2/(1-phi**2)
    Q0=np.linalg.inv(R)
    for i in range(S):
        mu0=m[i,yr]+g[mon]+hh@cs[i]
        prec=Q0.copy(); h=Q0@mu0
        wa=ahas[i]; prec[wa,wa]+=1/sA**2; h[wa]+=ya[i,wa]/sA**2
        wb=bhas[i]; prec[wb,wb]+=1/sB**2; h[wb]+=(yb[i,wb]-beta[yr[wb]])/sB**2
        L=np.linalg.cholesky(prec); mean=np.linalg.solve(prec,h)
        z=rng.standard_normal(T); x[i]=mean+np.linalg.solve(L.T,z)
    # beta
    for y in range(2):
        w=bhas&(yr[None,:]==y); r=yb[w]-x[w]; n=r.size
        beta[y]=rng.normal(r.mean(),sB/np.sqrt(n))
    # sA,sB
    r=ya[ahas]-x[ahas]; sA=np.sqrt(1/rng.gamma(1+r.size/2,1/(0.001+0.5*(r**2).sum())))
    r=yb[bhas]-x[bhas]-beta[yr[np.where(bhas)[1]]]; sB=np.sqrt(1/rng.gamma(1+r.size/2,1/(0.001+0.5*(r**2).sum())))
    # m given x: x_i ~ N(H m, R); prior m2~N(m1+d,tau^2)
    H=np.zeros((T,4)); H[yr==0,0]=1; H[yr==1,1]=1; H[:,2:]=hh
    HQ=H.T@Q0; P=HQ@H
    Pp=np.zeros((4,4)); Pp[:2,:2]=np.array([[1,-1],[-1,1]])/tau**2; Pp[2,2]=Pp[3,3]=1/om**2
    hp=np.array([-d,d,0,0])/tau**2
    for i in range(S):
        prec=P+Pp; h=HQ@(x[i]-g[mon])+hp
        L=np.linalg.cholesky(prec); bb=np.linalg.solve(prec,h)+np.linalg.solve(L.T,rng.standard_normal(4))
        m[i]=bb[:2]; cs[i]=bb[2:]
    om=np.sqrt(1/rng.gamma(1+S,1/(0.001+0.5*(cs**2).sum())))
    G=np.zeros((T,12)); G[idx,mon]=1
    GQ=G.T@Q0; Pg=S*(GQ@G)+np.eye(12); hg=GQ@((x-m[:,yr]-cs@hh.T).sum(0))
    Lg=np.linalg.cholesky(Pg); g=np.linalg.solve(Pg,hg)+np.linalg.solve(Lg.T,rng.standard_normal(12))
    gm=g.mean(); g-=gm; m+=gm
    dd=m[:,1]-m[:,0]
    d=rng.normal(dd.mean(),tau/np.sqrt(S))
    tau=np.sqrt(1/rng.gamma(1+S/2,1/(0.01+0.5*((dd-d)**2).sum())))
    # su, phi
    u=x-m[:,yr]-g[mon][None,:]-cs@hh.T
    # su given phi
    e=np.concatenate([u[:,0]*np.sqrt(1-phi**2), (u[:,1:]-phi*u[:,:-1]).ravel()])
    su=np.sqrt(1/rng.gamma(1+e.size/2,1/(0.001+0.5*(e**2).sum())))
    # phi MH
    def lp(p):
        if not (-0.99<p<0.99): return -np.inf
        e=np.concatenate([u[:,0]*np.sqrt(1-p**2),(u[:,1:]-p*u[:,:-1]).ravel()])
        return S*0.5*np.log(1-p**2)-0.5*(e**2).sum()/su**2
    pn=phi+rng.normal(0,0.05)
    if np.log(rng.random())<lp(pn)-lp(phi): phi=pn
    if it>=NIT//3:
        keep.append(dict(x=x.copy(),beta=beta.copy(),sA=sA,sB=sB,phi=phi,su=su,d=d,tau=tau,g=g.copy(),om=om))
    if it%500==0: print(it,beta.round(3),round(sA,3),round(sB,3),round(phi,3),round(su,3),round(d,3),round(tau,3),flush=True)
X=np.array([k['x'] for k in keep]); C=np.exp(X)
np.save(f'D_{sys.argv[1] if len(sys.argv)>1 else 0}.npy',C)
for k in ['sA','sB','phi','su','d','tau','om']: print(k,np.mean([kk[k] for kk in keep]))
print('g',np.mean([kk['g'] for kk in keep],0).round(3));print('beta',np.mean([kk['beta'] for kk in keep],0))
