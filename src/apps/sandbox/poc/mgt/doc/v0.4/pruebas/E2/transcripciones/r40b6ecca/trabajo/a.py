import pandas as pd, networkx as nx, numpy as np
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
E1=load('vista_1.csv');E2=load('vista_2.csv');C=load('candidatos.csv')
print(len(E1),len(E2),len(E1&E2),len(C))
print('C&E1',len(C&E1),'C&E2',len(C&E2),'C none',len(C-E1-E2))
print('E1 only not in C',len(E1-E2-C),'E2 only not in C',len(E2-E1-C))
nodes=set().union(*E1,*E2,*C); print(len(nodes))
