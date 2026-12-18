import pickle,numpy as np, networkx as nx
from scipy.optimize import minimize
groups,F=pickle.load(open('F.pkl','rb'))
import pandas as pd
def load(f):
    d=pd.read_csv(f); return [frozenset(x) for x in zip(d.u,d.v)]
E1=set(load('vista_1.csv'));E2=set(load('vista_2.csv'))
nodes=sorted(set().union(*E1,*E2))
G1=nx.Graph();G1.add_nodes_from(nodes);G1.add_edges_from(map(tuple,E1))
H=nx.Graph();H.add_nodes_from(nodes);H.add_edges_from(map(tuple,E1|E2))
idx={n:i for i,n in enumerate(nodes)}
A1=nx.to_numpy_array(G1,nodelist=nodes);AH=nx.to_numpy_array(H,nodelist=nodes)
# spectral embedding of normalized G1
def emb(A,k=12):
    d=A.sum(1)+1;Dm=1/np.sqrt(d);L=Dm[:,None]*A*Dm[None,:]
    w,V=np.linalg.eigh(L);V=V[:,-k:]*w[-k:];return V
V1=emb(A1);VH=emb(AH)
P3=A1@A1@A1;P3H=AH@AH@AH
com1=nx.community.louvain_communities(G1,seed=1);c1={n:i for i,c in enumerate(com1) for n in c}
print('louvain G1',len(com1),nx.community.modularity(G1,com1))
def extra(e,inG1,inH):
    u,v=tuple(e);i,j=idx[u],idx[v]
    p3=P3[i,j]-(inG1*(A1[i].sum()+A1[j].sum()-1)) # remove paths using the edge approx
    p3h=P3H[i,j]-(inH*(AH[i].sum()+AH[j].sum()-1))
    cs=V1[i]@V1[j]/(np.linalg.norm(V1[i])*np.linalg.norm(V1[j])+1e-9)
    csh=VH[i]@VH[j]/(np.linalg.norm(VH[i])*np.linalg.norm(VH[j])+1e-9)
    return [np.log1p(max(p3,0)),np.log1p(max(p3h,0)),cs,csh,float(c1[u]==c1[v])]
X={}
for k,es in groups.items():
    ex=np.array([extra(e,e in E1,e in (E1|E2)) for e in es])
    X[k]=np.hstack([np.log1p(F[k][:,[0,2,5,7,10,12,3,4,8,13]]),F[k][:,[1,6,11]],ex])
pickle.dump(X,open('X.pkl','wb'))
for k in X: print(k, np.round(X[k][:,-5:].mean(0),3))
