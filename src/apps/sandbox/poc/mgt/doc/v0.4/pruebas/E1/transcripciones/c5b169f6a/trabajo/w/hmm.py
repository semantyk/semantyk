import pandas as pd, numpy as np, sys, json
from scipy.stats import norm
from scipy.special import log_ndtr
from scipy.optimize import minimize
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
sites=sorted(set(A.sitio)|set(B.sitio)); S=len(sites); T=24
Aobs=np.full((S,T),np.nan); Acen=np.zeros((S,T),bool); Bobs=np.full((S,T),np.nan); Bcen=np.zeros((S,T),bool)
si={s:i for i,s in enumerate(sites)}
for r in A.itertuples():
    i,t=si[r.sitio],r.mes-1
    if r.resultado_mg_L=='ND': Acen[i,t]=True
    else: Aobs[i,t]=np.log(float(r.resultado_mg_L))
for r in B.itertuples():
    i,t=si[r.sitio],r.mes-1
    if r.resultado_ug_L<=1.6: Bcen[i,t]=True
    else: Bobs[i,t]=np.log(r.resultado_ug_L/1000)
NG=201
LDA=np.log(0.01); LDB=np.log(0.0032)
SEAS=sys.argv[1] if len(sys.argv)>1 else 'sin'
def unpack(th):
    d={}
    d['lk']=np.array([th[0],th[1]]); d['sA']=np.exp(th[2]); d['sB']=np.exp(th[3]); d['phi']=np.tanh(th[4]); d['sig']=np.exp(th[5])
    tt=np.arange(T)
    if SEAS in ('sin','sinY','sinA'): d['seas']=th[6]*np.cos(2*np.pi*tt/12)+th[7]*np.sin(2*np.pi*tt/12); n=8
    elif SEAS=='none': d['seas']=np.zeros(T); n=6
    else:
        e=np.r_[th[6:17],-np.sum(th[6:17])]; d['seas']=np.tile(e,2); n=17
    d['sB2']=np.exp(th[n]); d['mu']=th[n+1:n+1+S]
    if SEAS=='sinY':
        dl=th[n+1+S:n+1+2*S]; d['mu']=d['mu'][:,None]+np.where(tt>=12,dl[:,None]/2,-dl[:,None]/2)
    if SEAS=='sinA':
        am=np.exp(th[n+1+S:n+1+2*S]); d['seas']=am[:,None]*d['seas'][None,:]
    return d
def grid(d): 
    U=np.linspace(-4.5*d['sig'],4.5*d['sig'],NG); return U
def emis(d):
    U=grid(d)
    mu=d['mu'] if d['mu'].ndim==2 else d['mu'][:,None]
    se_=d['seas'] if d['seas'].ndim==2 else d['seas'][None,:]
    X=(mu+se_)[:,:,None]+U[None,None,:]  # S,T,G
    L=np.zeros(X.shape)
    sA=d['sA']; lk=np.where(np.arange(T)>=12,d['lk'][1],d['lk'][0])[None,:,None]
    sB=np.where(np.arange(T)>=12,d['sB2'],d['sB'])[None,:,None]
    a=np.nan_to_num(Aobs)[:,:,None]; m=~np.isnan(Aobs)[:,:,None]
    L+=np.where(m,-0.5*((a-X)/sA)**2-np.log(sA),0)
    L+=np.where(Acen[:,:,None],log_ndtr((LDA-X)/sA),0)
    b=np.nan_to_num(Bobs)[:,:,None]; m=~np.isnan(Bobs)[:,:,None]
    L+=np.where(m,-0.5*((b-X-lk)/sB)**2-np.log(sB),0)
    L+=np.where(Bcen[:,:,None],log_ndtr((LDB-X-lk)/sB),0)
    return L,X
def fb(d,back=False):
    phi,sig=d['phi'],d['sig']; U=grid(d); se=sig*np.sqrt(1-phi**2)
    K=norm.pdf(U[None,:],phi*U[:,None],se); K/=K.sum(1,keepdims=True)
    p0=norm.pdf(U,0,sig); p0/=p0.sum()
    L,X=emis(d); mx=L.max(2,keepdims=True); E=np.exp(L-mx)
    al=np.zeros((S,T,NG)); lc=np.zeros((S,T))
    p=np.tile(p0,(S,1))
    for t in range(T):
        if t>0: p=al[:,t-1]@K
        a=p*E[:,t]; c=a.sum(1)+1e-300; al[:,t]=a/c[:,None]; lc[:,t]=np.log(c)+mx[:,t,0]
    ll=lc.sum()-0.5*np.log(2*np.pi)*(np.sum(~np.isnan(Aobs))+np.sum(~np.isnan(Bobs)))
    if not back: return ll
    be=np.ones((S,T,NG))
    for t in range(T-2,-1,-1):
        b=(E[:,t+1]*be[:,t+1])@K.T; be[:,t]=b/b.sum(1,keepdims=True)
    post=al*be; post/=post.sum(2,keepdims=True)
    return ll,post,al,K,X,E
def nll(th):
    return -fb(unpack(th))
