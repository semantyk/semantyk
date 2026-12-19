import pandas as pd, numpy as np, sys
from scipy.stats import mannwhitneyu
L,U,N,XL,XU,XN,names=pd.read_pickle('feats.pkl')
init=sys.argv[1]; fdeg=int(sys.argv[2])
pu0,pn0,ll0,z,theta0,p1,rho,idx=pd.read_pickle(init)
K=theta0.shape[0]; n=len(idx)
v1=set(L); v2=set(frozenset(x) for x in zip(*[pd.read_csv('vista_2.csv')[k] for k in 'uv']))
O=np.zeros((n,n),int)
for e in v1|v2:
    u,v=[idx[x] for x in e]; t=1 if (e in v1 and e in v2) else (2 if e in v1 else 3); O[u,v]=O[v,u]=t
M=[(O==t).astype(float) for t in range(4)]
for t in range(4): np.fill_diagonal(M[t],0)
offd=1-np.eye(n); p2=0.828
mseed=int(sys.argv[3]) if len(sys.argv)>3 else -1
W=np.ones((n,n))
if mseed>=0:
    rr=np.random.default_rng(100+mseed); hid=[e for e in L+U if rr.random()<0.2]
    for e in hid:
        a,b=[idx[x] for x in e]; W[a,b]=W[b,a]=0
offd=offd*W
for t in range(4): M[t]=M[t]*W
s=np.ones(n); g=np.ones(n); rng=np.random.default_rng(0)
def probs(TH,R):
    return [TH*(1-p1)*(1-p2)+(1-TH)*(1-R), TH*p1*p2, TH*p1*(1-p2), TH*(1-p1)*p2+(1-TH)*R]
for outer in range(8):
    for inner in range(10):
        Z=np.eye(K)[z]
        TH=np.clip(np.outer(s,s)*(Z@theta0@Z.T),1e-5,0.995) if outer+inner>0 else np.clip(theta0[z][:,z],1e-5,.995)
        R=np.clip(rho*np.outer(g,g),1e-6,0.5)
        P=probs(TH,R)
        T=((M[1]+M[2]) + M[3]*(TH*(1-p1)*p2/P[3]) + M[0]*(TH*(1-p1)*(1-p2)/P[0]))*offd
        F=M[3]*(1-TH*(1-p1)*p2/P[3])
        Td=T.sum(1)
        # DC: s_i = Td_i / mean within block ; omega_ab = T_ab / (S_a S_b)
        bs=np.array([Td[z==a].mean() if (z==a).any() else 1 for a in range(K)])
        s=np.maximum(Td/np.maximum(bs[z],1e-9),0.05)
        Sa=Z.T@s
        theta0=np.clip((Z.T@T@Z)/np.maximum(Z.T@(np.outer(s,s)*offd)@Z,1e-9),1e-5,1)
        Et=T.sum()/2; p1=(M[1]+M[2]).sum()/2/Et
        if fdeg:
            Fd=F.sum(1); g=np.maximum(Fd/Fd.mean(),0.05)
        rho=F.sum()/2/((R/rho*(1-T)*offd).sum()/2)
    # ICM on z
    LPs=None
    for i in rng.permutation(n):
        Z=np.eye(K)[z]
        th=np.clip(s[i]*theta0[:,z]*s[None,:],1e-5,0.995)
        r=np.clip(rho*g[i]*g,1e-6,0.5)[None,:]
        P=probs(th,r)
        sc=sum((np.log(np.clip(P[t],1e-12,1))*M[t][i][None,:]).sum(1) for t in range(4))
        z[i]=int(np.argmax(sc))
Z=np.eye(K)[z]
TH=np.clip(np.outer(s,s)*(Z@theta0@Z.T),1e-5,0.995); R=np.clip(rho*np.outer(g,g),1e-6,0.5); P=probs(TH,R)
ll=sum((M[t]*np.log(np.clip(P[t],1e-12,1))*offd).sum()/2 for t in range(4))
post2=TH*(1-p1)*p2/P[3]
G=lambda S,A: np.array([A[idx[a],idx[b]] for a,b in map(tuple,S)])
lU=G(U,np.log(TH*(1-p1)*p2/((1-TH)*R))); lL=G(L,np.log(TH*(1-p1)*p2/((1-TH)*R)))
post0=TH*(1-p1)*(1-p2)/P[0]
hl=[e for e in L if W[idx[tuple(e)[0]],idx[tuple(e)[1]]]==0]; hu=[e for e in U if W[idx[tuple(e)[0]],idx[tuple(e)[1]]]==0]
LR=np.log(TH*(1-p1)*p2/((1-TH)*R))
if mseed>=0: a_,b_=G(hl,LR),G(hu,LR); print('HELDOUT AUC',round(mannwhitneyu(a_,b_).statistic/len(a_)/len(b_),4),len(hl),len(hu))
print(init,fdeg,'ll',round(ll,1),'p1',round(p1,3),'E',round(Et),'sumpostU',G(U,post2).sum().round(0),'sumpostN',G(N,post0).sum().round(1),'AUC',round(mannwhitneyu(lL,lU).statistic/len(lL)/len(lU),4))
if mseed<0: pd.to_pickle((lL,lU,G(N,np.log(TH*(1-p1)*(1-p2)/((1-TH)*(1-R))))),f'dc_{init}_{fdeg}.pkl')
