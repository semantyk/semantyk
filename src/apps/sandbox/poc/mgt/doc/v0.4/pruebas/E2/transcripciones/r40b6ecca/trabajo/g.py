import pandas as pd, numpy as np, networkx as nx
from networkx.algorithms.community import louvain_communities
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
E1=load('vista_1.csv');E2=load('vista_2.csv');C=load('candidatos.csv')
nodes=sorted(set().union(*E1,*E2,*C))
G=nx.Graph(); G.add_nodes_from(nodes); G.add_edges_from(tuple(e) for e in E1)
best=None
for s in range(10):
    c=louvain_communities(G,seed=s,resolution=1.0)
    m=nx.algorithms.community.modularity(G,c)
    if best is None or m>best[0]: best=(m,c)
c=best[1]; print(len(c),sorted(map(len,c))[::-1],best[0])
lab={n:i for i,s in enumerate(c) for n in s}
K=len(c); sz=np.array([len(s) for s in c])
def cnt(S):
    M=np.zeros((K,K))
    for e in S:
        a,b=sorted(lab[x] for x in e); M[a,b]+=1
    return M
B=cnt(E1&E2); O1=cnt(E1-E2); O2=cnt(E2-E1); NN=cnt(C-E1-E2)
npairs=np.outer(sz,sz).astype(float); np.fill_diagonal(npairs,sz*(sz-1)/2)
iu=np.triu_indices(K)
b=B[iu];o2=O2[iu];n=npairs[iu];o1=O1[iu];nn=NN[iu]
# o2 = b*k + f*n ; k=(1-p1)/p1 ; least squares / poisson
from scipy.optimize import nnls
sol,_=nnls(np.column_stack([b,n]),o2); print('k',sol[0],'p1',1/(1+sol[0]),'f',sol[1])
intra=iu[0]==iu[1]
for i in range(len(b)):
    if intra[i] or b[i]>3: print(iu[0][i],iu[1][i],'n',int(n[i]),'both',int(b[i]),'o1',int(o1[i]),'o2',int(o2[i]),'none',int(nn[i]))
print('inter totals both',b[~intra].sum(),'o1',o1[~intra].sum(),'o2',o2[~intra].sum(),'n',n[~intra].sum(),'none',nn[~intra].sum())
import pickle; pickle.dump(lab,open('lab.pkl','wb'))
