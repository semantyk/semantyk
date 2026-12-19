import pandas as pd, networkx as nx, numpy as np
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
E1=load('vista_1.csv');E2=load('vista_2.csv');C=load('candidatos.csv')
print(len(E1),len(E2),len(E1&E2),len(C))
print('C in1',len(C&E1),'C in2',len(C&E2),'neither',len(C-E1-E2))
nodes=set().union(*E1,*E2,*C);print(len(nodes))
G1=nx.Graph(list(map(tuple,E1)));G2=nx.Graph(list(map(tuple,E2)))
for G in (G1,G2):
    print(G.number_of_nodes(),nx.transitivity(G),np.mean([d for _,d in G.degree()]))
