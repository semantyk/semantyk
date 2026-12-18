import pandas as pd, numpy as np, networkx as nx, sys
L,U,N,XL,XU,XN,names=pd.read_pickle('feats.pkl')
fold_k=int(sys.argv[1]); K=int(sys.argv[2]); KF=5
c=pd.read_csv('candidatos.csv')
nodes=sorted(set(x for e in L+U+N for x in e)|set(c.u)|set(c.v)); n=len(nodes); idx={x:i for i,x in enumerate(nodes)}
v1=set(L); v2=set(frozenset(x) for x in zip(*[pd.read_csv('vista_2.csv')[k] for k in 'uv']))
rng0=np.random.default_rng(7); allE=L+U; fold=rng0.integers(0,KF,len(allE))
O=np.zeros((n,n),int)
for e in v1|v2:
    u,v=[idx[x] for x in e]; t=1 if (e in v1 and e in v2) else (2 if e in v1 else 3); O[u,v]=O[v,u]=t
W=np.ones((n,n)); np.fill_diagonal(W,0)
hid=[e for e,f in zip(allE,fold) if f==fold_k]
for e in hid:
    a,b=[idx[x] for x in e]; W[a,b]=W[b,a]=0
M=[(O==t).astype(float)*W for t in range(4)]
offd=W
p2=0.828; p1=0.57; rho=0.017; rng=np.random.default_rng(fold_k)
G=nx.Graph(); G.add_nodes_from(range(n))
for i,j in zip(*np.nonzero(np.triu(O*W))): G.add_edge(i,j,weight=1.0 if O[i,j]<3 else 0.4)
com=sorted(nx.community.louvain_communities(G,seed=fold_k),key=len,reverse=True)
z=np.zeros(n,int)
for a,cc in enumerate(com):
    for i in cc: z[i]=a if a<K else rng.integers(K)
def probs(TH,R): return [TH*(1-p1)*(1-p2)+(1-TH)*(1-R), TH*p1*p2, TH*p1*(1-p2), TH*(1-p1)*p2+(1-TH)*R]
res={}
for mode in ['sbm','dc']:
    s=np.ones(n); g=np.ones(n); theta=np.full((K,K),0.05)
    for outer in range(10 if mode=='sbm' else 8):
        for inner in range(10):
            Z=np.eye(K)[z]
            TH=np.clip(np.outer(s,s)*(Z@theta@Z.T),1e-5,0.995); R=np.clip(rho*np.outer(g,g),1e-6,0.5)
            P=probs(TH,R)
            T=((M[1]+M[2]) + M[3]*(TH*(1-p1)*p2/P[3]) + M[0]*(TH*(1-p1)*(1-p2)/P[0]))*offd
            F=M[3]*(1-TH*(1-p1)*p2/P[3])
            if mode=='dc':
                Td=T.sum(1); bs=np.array([Td[z==a].mean() if (z==a).any() else 1 for a in range(K)])
                s=np.maximum(Td/np.maximum(bs[z],1e-9),0.05)
                Fd=F.sum(1); g=np.maximum(Fd/Fd.mean(),0.05)
            theta=np.clip((Z.T@T@Z)/np.maximum(Z.T@(np.outer(s,s)*offd)@Z,1e-9),1e-5,1)
            p1=(M[1]+M[2]).sum()/T.sum()
            rho=F.sum()/((R/rho*(1-T)*offd).sum())
        ch=0
        for i in rng.permutation(n):
            th=np.clip(s[i]*theta[:,z]*s[None,:],1e-5,0.995); r=np.clip(rho*g[i]*g,1e-6,0.5)[None,:]
            P=probs(th,r)
            sc=sum((np.log(np.clip(P[t],1e-12,1))*M[t][i][None,:]).sum(1) for t in range(4))
            a=int(np.argmax(sc)); ch+=a!=z[i]; z[i]=a
        if ch==0 and outer>1: break
    Z=np.eye(K)[z]
    TH=np.clip(np.outer(s,s)*(Z@theta@Z.T),1e-5,0.995); R=np.clip(rho*np.outer(g,g),1e-6,0.5)
    LR=np.log(TH*(1-p1)*p2/((1-TH)*R)); L0=np.log(TH*(1-p1)*(1-p2)/((1-TH)*(1-R)))
    res[mode]=({e:LR[idx[tuple(e)[0]],idx[tuple(e)[1]]] for e in hid},{e:L0[idx[tuple(e)[0]],idx[tuple(e)[1]]] for e in N},p1,rho)
pd.to_pickle(res,f'hon_{fold_k}_{K}.pkl')
print(fold_k,K,'done',res['sbm'][2],res['dc'][2])
