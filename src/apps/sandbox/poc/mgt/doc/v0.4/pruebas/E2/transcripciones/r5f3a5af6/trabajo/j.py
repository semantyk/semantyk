import pandas as pd, numpy as np, networkx as nx, random, sys
from collections import defaultdict
L,U,N,XL,XU,XN,names=pd.read_pickle('feats.pkl')
Ls=set(L)
w2=float(sys.argv[1]); res=float(sys.argv[2]); K=5
rng=np.random.default_rng(0)
allE=L+U; fold=dict(zip(allE,rng.integers(0,K,len(allE))))
for e in N: fold[e]=rng.integers(0,K)
nodes=sorted(set(x for e in L+U+N for x in e))
out={}
for k in range(K):
    G=nx.Graph(); G.add_nodes_from(nodes)
    for e in allE:
        if fold[e]!=k: G.add_edge(*tuple(e),weight=1.0 if e in Ls else w2)
    coms=[]
    for s in range(3):
        com=nx.community.louvain_communities(G,seed=s,resolution=res,weight='weight')
        coms.append({n:i for i,cc in enumerate(com) for n in cc})
    for e in list(fold):
        if fold[e]==k:
            u,v=tuple(e); out[e]=np.mean([m[u]==m[v] for m in coms])
sL=np.array([out[e] for e in L]); sU=np.array([out[e] for e in U]); sN=np.array([out[e] for e in N])
# random pair baseline using last model
print(w2,res,'same L',sL.mean().round(3),'U',sU.mean().round(3),'N',sN.mean().round(3),'pi_est(if F=rand ~?)')
from scipy.stats import mannwhitneyu
print('AUC L vs U',mannwhitneyu(sL,sU).statistic/len(sL)/len(sU))
pd.to_pickle((sL,sU,sN),f'same_{w2}_{res}.pkl')
