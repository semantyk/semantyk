import pandas as pd, networkx as nx, numpy as np
from networkx.algorithms import community as cm
v1=pd.read_csv('vista_1.csv'); v2=pd.read_csv('vista_2.csv'); c=pd.read_csv('candidatos.csv')
f=lambda d:set(frozenset(x) for x in zip(d.u,d.v))
E1,E2,C=f(v1),f(v2),f(c)
nodes=sorted(set().union(*E1,*E2,*C))
G1=nx.Graph([tuple(e) for e in E1]); G1.add_nodes_from(nodes)
G2=nx.Graph([tuple(e) for e in E2]); G2.add_nodes_from(nodes)
B=nx.Graph([tuple(e) for e in E1&E2]); B.add_nodes_from(nodes)
comms=cm.louvain_communities(G1,seed=1)
print(len(comms),sorted(len(x) for x in comms)[::-1][:20], cm.modularity(G1,comms))
lab={n:i for i,cc in enumerate(comms) for n in cc}
def same(E): return np.mean([lab[a]==lab[b] for a,b in map(tuple,E)])
print('same comm: E1',same(E1),'E1&E2',same(E1&E2),'E2only',same(E2-E1),'none',same(C-E1-E2))
def cn(G,E): return np.array([len(set(G[a])&set(G[b])) for a,b in map(tuple,E)])
for nm,E in [('E1&E2',E1&E2),('E1only',E1-E2),('E2only',E2-E1),('none',C-E1-E2)]:
    x=cn(G1,E); y=cn(G2,E)
    print(nm, 'cnG1',x.mean(),(x>0).mean(),'cnG2',y.mean(),np.percentile(y,[10,50,90]))
# degree products
d1=dict(G1.degree()); d2=dict(G2.degree())
for nm,E in [('E1&E2',E1&E2),('E1only',E1-E2),('E2only',E2-E1),('none',C-E1-E2)]:
    print(nm,'deg1 sum',np.mean([d1[a]+d1[b] for a,b in map(tuple,E)]),'deg2',np.mean([d2[a]+d2[b] for a,b in map(tuple,E)]))
