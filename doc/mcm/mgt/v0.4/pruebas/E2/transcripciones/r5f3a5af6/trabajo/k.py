import pandas as pd, numpy as np, networkx as nx, sys
from scipy.stats import mannwhitneyu
L,U,N,XL,XU,XN,names=pd.read_pickle('feats.pkl')
Ls=set(L); v1=Ls
B=[e for e in L]  # all V1
c=pd.read_csv('candidatos.csv')
nodes=sorted(set(x for e in L+U+N for x in e)|set(c.u)|set(c.v)); n=len(nodes); idx={x:i for i,x in enumerate(nodes)}
v2=set(frozenset(x) for x in zip(*[pd.read_csv('vista_2.csv')[k] for k in 'uv']))
O=np.zeros((n,n),int)  # 0 none,1 Bboth,2 v1only,3 v2only
for e in v1|v2:
    u,v=[idx[x] for x in e]; t=1 if (e in v1 and e in v2) else (2 if e in v1 else 3); O[u,v]=O[v,u]=t
K=int(sys.argv[1]); seed=int(sys.argv[2]); dc=int(sys.argv[3]) if len(sys.argv)>3 else 0
rng=np.random.default_rng(seed)
# init via louvain on weighted union
G=nx.Graph(); G.add_nodes_from(range(n))
for i in range(n):
    for j in range(i+1,n):
        if O[i,j]: G.add_edge(i,j,weight=1.0 if O[i,j]<3 else 0.4)
com=nx.community.louvain_communities(G,seed=seed,resolution=1.0)
com=sorted(com,key=len,reverse=True)
q=np.full((n,K),1e-3)
for a,cc in enumerate(com):
    for i in cc: q[i,a%K]+=1
q+=rng.random((n,K))*0.3; q/=q.sum(1,keepdims=True)
p2=0.828; p1=0.58; rho=0.017
M=[(O==t).astype(float) for t in range(4)]
for t in range(4): np.fill_diagonal(M[t],0)
offd=1-np.eye(n)
for it in range(60):
    # M-step: expected true weight for each pair type, given q -> theta
    # pair-level posterior prob true depends on theta_ab; do EM with current theta
    if it==0:
        theta=np.full((K,K),0.05)
    for inner in range(3):
        th=q@theta@q.T  # approx mixture theta per pair (mean-field approx)
        P=[th*p1*p2, th*p1*(1-p2), th*(1-p1)*p2+(1-th)*rho, th*(1-p1)*(1-p2)+(1-th)*(1-rho)]
        # posterior true per pair
        T=(M[1]+M[2]) + M[3]*(th*(1-p1)*p2/P[2]) + M[0]*(th*(1-p1)*(1-p2)/P[3])
        T*=offd
        num=q.T@T@q; den=q.T@offd@q
        theta=np.clip(num/den,1e-4,0.999)
        Et=T.sum()/2
        p1=(M[1]+M[2]).sum()/2/Et
        fal=(M[3]*(1-th*(1-p1)*p2/P[2])).sum()/2
        rho=fal/(((1-T)*offd).sum()/2)
    # E-step mean field over nodes
    lt=[np.log(np.clip(x,1e-12,1)) for x in None or []]
    lth=theta; 
    LP=[np.log(lth*p1*p2), np.log(lth*p1*(1-p2)), np.log(lth*(1-p1)*p2+(1-lth)*rho), np.log(lth*(1-p1)*(1-p2)+(1-lth)*(1-rho))]
    S=sum(M[t]@q@LP[t].T for t in range(4))  # n x K
    S-=S.max(1,keepdims=True); qn=np.exp(S); qn/=qn.sum(1,keepdims=True)
    q=0.5*q+0.5*qn
ll=sum((M[t]*np.log(np.clip([th*p1*p2, th*p1*(1-p2), th*(1-p1)*p2+(1-th)*rho, th*(1-p1)*(1-p2)+(1-th)*(1-rho)][t],1e-12,1))).sum()/2 for t in range(4))
th=q@theta@q.T
post2=th*(1-p1)*p2/(th*(1-p1)*p2+(1-th)*rho)
post0=th*(1-p1)*(1-p2)/(th*(1-p1)*(1-p2)+(1-th)*(1-rho))
pu=np.array([post2[idx[a],idx[b]] for a,b in map(tuple,U)])
pn=np.array([post0[idx[a],idx[b]] for a,b in map(tuple,N)])
thL=np.array([th[idx[a],idx[b]] for a,b in map(tuple,L)]); thU=np.array([th[idx[a],idx[b]] for a,b in map(tuple,U)])
print(f'K{K} s{seed} ll {ll:.1f} p1 {p1:.3f} rho {rho:.4f} E {Et:.0f} sumpostU {pu.sum():.0f} sumpostN {pn.sum():.1f} AUC {mannwhitneyu(thL,thU).statistic/len(thL)/len(thU):.4f} hard {np.bincount(q.argmax(1),minlength=K)} maxq {q.max(1).mean():.3f}')
pd.to_pickle((pu,pn,ll),f'sbm_{K}_{seed}.pkl')
