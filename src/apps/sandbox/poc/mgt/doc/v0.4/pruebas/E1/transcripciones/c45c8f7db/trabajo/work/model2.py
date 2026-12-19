import pandas as pd, numpy as np, json, sys
from scipy.special import ndtr, log_ndtr
from scipy.optimize import minimize
D='/tmp/e1/c45c8f7db/'
A=pd.read_csv(D+'lab_A.csv'); B=pd.read_csv(D+'lab_B.csv'); AL=pd.read_csv(D+'alertas.csv')
sites=sorted(set(A.sitio)|set(B.sitio)); S=len(sites); T=24
aval=np.full((S,T),np.nan); and_=np.zeros((S,T),bool); bval=np.full((S,T),np.nan); bcen=np.zeros((S,T),bool)
si={s:i for i,s in enumerate(sites)}
for r in A.itertuples():
    i,t=si[r.sitio],r.mes-1
    if r.resultado_mg_L=='ND': and_[i,t]=True
    else: aval[i,t]=np.log(float(r.resultado_mg_L))
BFLOOR=1.6
for r in B.itertuples():
    i,t=si[r.sitio],r.mes-1
    bval[i,t]=np.log(r.resultado_ug_L/1000)
    if r.resultado_ug_L<=BFLOOR+1e-9: bcen[i,t]=True
hasA=~np.isnan(aval); hasB=~np.isnan(bval)&~bcen
aF=np.nan_to_num(aval); bF=np.nan_to_num(bval)
NZ=161
Z=np.linspace(-3,3,NZ)
yr=np.array([0]*12+[1]*12); moy=np.arange(T)%12
LDA=np.log(0.01); LDB=np.log(BFLOOR/1000)
OPT=dict(bfloor_cens=True)
def unpack(p):
    phi=np.tanh(p[0]); se=np.exp(p[1]); sa=np.exp(p[2]); sb=np.exp(p[3]); lk=p[4:6]; ca,cb=p[6],p[7]; mu=p[8:8+S]
    return phi,se,sa,sb,lk,ca,cb,mu
def season(ca,cb): return ca*np.cos(2*np.pi*moy/12)+cb*np.sin(2*np.pi*moy/12)
def logemis(p):
    phi,se,sa,sb,lk,ca,cb,mu=unpack(p)
    m=mu[:,None]+season(ca,cb)[None,:]       # S,T
    X=m[:,:,None]+Z[None,None,:]             # S,T,Z
    lL=np.zeros_like(X)
    lL+=np.where(hasA[:,:,None], -0.5*((aF[:,:,None]-X)/sa)**2-np.log(sa), 0)
    lL+=np.where(and_[:,:,None], log_ndtr((LDA-X)/sa), 0)
    MB=X+lk[yr][None,:,None]
    lL+=np.where(hasB[:,:,None], -0.5*((bF[:,:,None]-MB)/sb)**2-np.log(sb), 0)
    if OPT['bfloor_cens']:
        lL+=np.where(bcen[:,:,None], log_ndtr((LDB-MB)/sb), 0)
    return lL,X
def kern(phi,se):
    K=np.exp(-0.5*((Z[None,:]-phi*Z[:,None])/se)**2); K/=K.sum(1,keepdims=True)
    prior=np.exp(-0.5*(Z*np.sqrt(1-phi**2)/se)**2); prior/=prior.sum()
    return K,prior
def fb(p,post=False):
    phi,se,sa,sb,lk,ca,cb,mu=unpack(p)
    lL,X=logemis(p)
    mx=lL.max(2,keepdims=True); L=np.exp(lL-mx); ll=mx.sum()
    K,prior=kern(phi,se)
    f=np.zeros_like(L)
    a=prior[None,:]*L[:,0]; c=a.sum(1); ll+=np.log(c).sum(); f[:,0]=a/c[:,None]
    for t in range(1,T):
        a=(f[:,t-1]@K)*L[:,t]; c=a.sum(1); ll+=np.log(c).sum(); f[:,t]=a/c[:,None]
    if not post: return ll
    P=np.zeros_like(L); P[:,-1]=f[:,-1]; b=np.ones((S,NZ))
    for t in range(T-2,-1,-1):
        b=(b*L[:,t+1])@K.T; b/=b.sum(1,keepdims=True)
        q=f[:,t]*b; P[:,t]=q/q.sum(1,keepdims=True)
    return ll,P,X
def negll(p): return -fb(p)
def init():
    mu0=[]
    for i in range(S):
        v=np.concatenate([aval[i][hasA[i]], (bval[i]-np.where(yr==0,np.log(2.54),np.log(0.58)))[hasB[i]]])
        mu0.append(np.mean(v) if len(v) else np.log(0.002))
    return np.array([np.arctanh(0.5),np.log(0.3),np.log(0.08),np.log(0.08),np.log(2.54),np.log(0.58),-0.25,-0.1]+mu0)
def fit(p0=None,fixed=None):
    p0=init() if p0 is None else p0
    r=minimize(negll,p0,method='L-BFGS-B',options={'maxiter':500})
    return r
if __name__=='__main__':
    import time; p0=init(); t=time.time(); print(negll(p0),time.time()-t)
    r=fit(p0); print(r.fun,r.message,r.nit)
    np.save(D+'work/p2.npy',r.x)
    phi,se,sa,sb,lk,ca,cb,mu=unpack(r.x)
    print('phi',phi,'se',se,'sa',sa,'sb',sb,'k',np.exp(lk),'season',ca,cb)
