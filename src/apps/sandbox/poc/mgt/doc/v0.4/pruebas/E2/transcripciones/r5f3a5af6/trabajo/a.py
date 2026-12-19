import pandas as pd, networkx as nx, numpy as np
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
v1=load('vista_1.csv'); v2=load('vista_2.csv'); c=pd.read_csv('candidatos.csv')
cs=[frozenset(x) for x in zip(c.u,c.v)]
print(len(v1),len(v2),len(v1&v2))
print('cand in v1',sum(p in v1 for p in cs),'in v2',sum(p in v2 for p in cs),'none',sum(p not in v1 and p not in v2 for p in cs))
for name,s in [('v1',v1),('v2',v2)]:
    G=nx.Graph([tuple(e) for e in s]); print(name,G.number_of_nodes(),nx.transitivity(G),nx.average_clustering(G))
G=nx.Graph([tuple(e) for e in v1&v2]); print('both',G.number_of_nodes(),nx.transitivity(G))
