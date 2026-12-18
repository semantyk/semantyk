import pandas as pd, numpy as np, networkx as nx
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
E1=load('vista_1.csv');E2=load('vista_2.csv');C=load('candidatos.csv')
nodes=sorted(set().union(*E1,*E2,*C)); idx={n:i for i,n in enumerate(nodes)}; N=len(nodes)
def adj(E):
    A=np.zeros((N,N))
    for e in E: u,v=[idx[x] for x in e]; A[u,v]=A[v,u]=1
    return A
A1=adj(E1); A2=adj(E2); AF=adj(E2-E1); AB=adj(E1&E2)
for nm,A in [('A1',A1),('A2',A2),('A2only',AF)]:
    d=A.sum(1); Dm=np.diag(1/np.sqrt(np.maximum(d,1))); L=Dm@A@Dm
    w=np.linalg.eigvalsh(A); print(nm,'top eig A',w[-12:][::-1].round(2),'bottom',w[:4].round(2))
G=nx.Graph(); G.add_edges_from(tuple(e) for e in E1)
from networkx.algorithms.community import louvain_communities, modularity
c=louvain_communities(G,seed=0); print('louvain V1',len(c),sorted(map(len,c))[::-1][:15],modularity(G,c))
H=nx.Graph(); H.add_edges_from(tuple(e) for e in E2)
# fraction intra-community for groups using V1 communities
lab={}
for i,s in enumerate(c):
    for n in s: lab[n]=i
for nm,S in [('both',E1&E2),('E1only',E1-E2),('E2only',E2-E1),('none',C-E1-E2)]:
    print(nm, np.mean([lab.get(tuple(e)[0],-1)==lab.get(tuple(e)[1],-2) for e in S]).round(3))
