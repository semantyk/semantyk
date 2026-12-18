import pandas as pd, numpy as np, networkx as nx
L,U,N,XL,XU,XN,names=pd.read_pickle('feats.pkl')
G=nx.Graph([tuple(e) for e in L])
for res in [1.0]:
    for seed in [0,1]:
        com=nx.community.louvain_communities(G,seed=seed,resolution=res)
        m={n:i for i,cc in enumerate(com) for n in cc}
        same=lambda S: np.mean([m.get(tuple(e)[0],-1)==m.get(tuple(e)[1],-2) for e in S])
        print(res,seed,len(com),sorted(map(len,com))[-10:],'L',same(L),'U',same(U),'N',same(N), nx.community.modularity(G,com))
