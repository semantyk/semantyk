import pandas as pd, numpy as np, networkx as nx, sys
from scipy.stats import mannwhitneyu
L,U,N,XL,XU,XN,names=pd.read_pickle('feats.pkl')
v1=set(L)
c=pd.read_csv('candidatos.csv')
nodes=sorted(set(x for e in L+U+N for x in e)|set(c.u)|set(c.v)); n=len(nodes); idx={x:i for i,x in enumerate(nodes)}
v2=set(frozenset(x) for x in zip(*[pd.read_csv('vista_2.csv')[k] for k in 'uv']))
O=np.zeros((n,n),int)
for e in v1|v2:
    u,v=[idx[x] for x in e]; t=1 if (e in v1 and e in v2) else (2 if e in v1 else 3); O[u,v]=O[v,u]=t
K=int(sys.argv[1]); seed=int(sys.argv[2]); res=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
rng=np.random.default_rng(seed)
G=nx.Graph(); G.add_nodes_from(range(n))
for i,j in zip(*np.nonzero(np.triu(O))): G.add_edge(i,j,weight=1.0 if O[i,j]<3 else 0.4)
com=sorted(nx.community.louvain_communities(G,seed=seed,resolution=res),key=len,reverse=True)
z=np.zeros(n,int)
for a,cc in enumerate(com):
    for i in cc: z[i]=a if a<K else rng.integers(K)
M=[(O==t).astype(float) for t in range(4)]
for t in range(4): np.fill_diagonal(M[t],0)
offd=1-np.eye(n)
p2=0.828; p1=0.58; rho=0.017
def mstep(z,p1,rho):
    Z=np.eye(K)[z]
    theta=np.full((K,K),0.05)
    for inner in range(20):
        th=theta[z][:,z]
        P2=th*(1-p1)*p2+(1-th)*rho; P0=th*(1-p1)*(1-p2)+(1-th)*(1-rho)
        T=((M[1]+M[2]) + M[3]*(th*(1-p1)*p2/P2) + M[0]*(th*(1-p1)*(1-p2)/P0))*offd
        theta=np.clip((Z.T@T@Z)/np.maximum(Z.T@offd@Z,1),1e-4,0.999)
        Et=T.sum()/2; p1=(M[1]+M[2]).sum()/2/Et
        rho=(M[3]*(1-th*(1-p1)*p2/P2)).sum()/2/(((1-T)*offd).sum()/2)
    return theta,p1,rho,Et
def LPs(theta,p1,rho):
    return [np.log(np.clip(x,1e-12,1)) for x in [theta*(1-p1)*(1-p2)+(1-theta)*(1-rho), theta*p1*p2, theta*p1*(1-p2), theta*(1-p1)*p2+(1-theta)*rho]]
for sweep in range(15):
    theta,p1,rho,Et=mstep(z,p1,rho)
    LP=LPs(theta,p1,rho)
    ch=0
    for i in rng.permutation(n):
        Z=np.eye(K)[z]
        C=[M[t][i]@Z for t in range(4)]  # K counts per type
        sc=sum(LP[t]@C[t] for t in range(4))  # score per a
        a=int(np.argmax(sc))
        if a!=z[i]: z[i]=a; ch+=1
    if ch==0: break
theta,p1,rho,Et=mstep(z,p1,rho)
th=theta[z][:,z]
ll=sum((M[t]*LPs(theta,p1,rho)[t][z][:,z]).sum()/2 for t in range(4))
post2=th*(1-p1)*p2/(th*(1-p1)*p2+(1-th)*rho)
post0=th*(1-p1)*(1-p2)/(th*(1-p1)*(1-p2)+(1-th)*(1-rho))
g=lambda S,A: np.array([A[idx[a],idx[b]] for a,b in map(tuple,S)])
pu=g(U,post2); pn=g(N,post0); thL=g(L,th); thU=g(U,th)
print(f'K{K} s{seed} r{res} ll {ll:.1f} sw {sweep} p1 {p1:.3f} rho {rho:.4f} E {Et:.0f} sumpostU {pu.sum():.0f} sumpostN {pn.sum():.1f} AUC {mannwhitneyu(thL,thU).statistic/len(thL)/len(thU):.4f} sizes {np.bincount(z,minlength=K)} diag {np.diag(theta).round(2)} off {theta[~np.eye(K,dtype=bool)].mean():.4f}')
pd.to_pickle((pu,pn,ll,z,theta,p1,rho,idx),f'sbm2_{K}_{seed}_{res}.pkl')
