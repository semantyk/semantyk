import pandas as pd, numpy as np, networkx as nx, random
from collections import defaultdict
L,U,N,XL,XU,XN,names=pd.read_pickle('feats.pkl')
K=5; rng=np.random.default_rng(0)
nodes=set(x for e in L+U+N for x in e)
foldL=rng.integers(0,K,len(L)); foldU=rng.integers(0,K,len(U)); foldN=rng.integers(0,K,len(N))
models=[]
for k in range(K):
    G=nx.Graph([tuple(e) for e,f in zip(L,foldL) if f!=k]); G.add_nodes_from(nodes)
    com=nx.community.louvain_communities(G,seed=k)
    m={n:i for i,cc in enumerate(com) for n in cc}
    sz=defaultdict(int)
    for n in nodes: sz[m[n]]+=1
    cnt=defaultdict(int)
    for a,b in G.edges(): cnt[frozenset((m[a],m[b]))]+=1
    deg=dict(G.degree())
    tot=sum(deg[n] for n in nodes)
    vol=defaultdict(float)
    for n in nodes: vol[m[n]]+=deg[n]
    models.append((m,sz,cnt,deg,vol,tot))
def cf(p,k):
    m,sz,cnt,deg,vol,tot=models[k]; u,v=tuple(p); a,b=m[u],m[v]
    e=cnt[frozenset((a,b))]
    # DC-SBM rate: e_ab * k_u k_v / (vol_a vol_b)
    rate=(e+0.1)*(deg[u]+.5)*(deg[v]+.5)/((vol[a]+1)*(vol[b]+1))*(2 if a!=b else 1)
    return [float(a==b), np.log(rate)]
FL=np.array([cf(e,k) for e,k in zip(L,foldL)]); FU=np.array([cf(e,k) for e,k in zip(U,foldU)]); FN=np.array([cf(e,k) for e,k in zip(N,foldN)])
print('same L',FL[:,0].mean(),'U',FU[:,0].mean(),'N',FN[:,0].mean())
print('lograte L',FL[:,1].mean(),'U',FU[:,1].mean(),'N',FN[:,1].mean())
# random pairs
rp=[]
nl=sorted(nodes)
for _ in range(3000):
    u,v=random.sample(nl,2); rp.append(cf(frozenset((u,v)),random.randrange(K)))
rp=np.array(rp); print('rand same',rp[:,0].mean(),'lograte',rp[:,1].mean())
pd.to_pickle((FL,FU,FN,rp),'cf.pkl')
