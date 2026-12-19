import pandas as pd, networkx as nx, numpy as np
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
E1=load('vista_1.csv');E2=load('vista_2.csv');C=load('candidatos.csv')
G=nx.Graph(); G.add_edges_from(tuple(e) for e in E1)
H=nx.Graph(); H.add_edges_from(tuple(e) for e in E2)
for g,n in [(G,'V1'),(H,'V2')]:
    d=np.array([x for _,x in g.degree()])
    print(n,g.number_of_nodes(),g.number_of_edges(),'deg mean',d.mean(),'max',d.max(),'clust',nx.average_clustering(g),'trans',nx.transitivity(g))
F=nx.Graph(); F.add_edges_from(tuple(e) for e in E2-E1)
d=np.array([x for _,x in F.degree()]);print('E2only deg',d.mean(),d.max(),nx.transitivity(F))
B=nx.Graph(); B.add_edges_from(tuple(e) for e in E2&E1); print('both trans',nx.transitivity(B))
# common neighbors in G for groups
def cn(e,g):
    u,v=tuple(e); 
    if u not in g or v not in g: return 0
    return len(set(g[u])&set(g[v]))
import collections
for name,S in [('E1only',E1-E2),('E2only',E2-E1),('none',C-E1-E2)]:
    c=[cn(e,G) for e in S]; print(name,collections.Counter(c).most_common(10))
# random pairs
nodes=list(H.nodes()); rng=np.random.default_rng(0)
c=[cn(frozenset(rng.choice(nodes,2,replace=False)),G) for _ in range(2000)];print('rand',collections.Counter(c).most_common(10))
