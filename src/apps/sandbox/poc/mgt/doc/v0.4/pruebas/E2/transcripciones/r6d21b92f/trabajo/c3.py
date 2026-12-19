exec(open('c.py').read().split('F=np.zeros')[0])
import networkx as nx
from networkx.algorithms import community as cm
prob=np.load('prob.npy')
def wadj(mask):
    A=sp.coo_matrix((prob[mask],(P[mask,0],P[mask,1])),shape=(N,N)); return (A+A.T).tocsr()
F2=np.zeros((len(pairs),6))
for k in range(K):
    o=fold==k
    A1=adj(in1&~o); A2=adj(in2&~o); Ac=wadj(~o)
    S=np.where(o)[0]; a=P[S,0]; b=P[S,1]
    Xc=emb(Ac,16); Xc8=emb(Ac,8); X1_8=emb(A1,8)
    G=nx.from_scipy_sparse_array(Ac); com=cm.louvain_communities(G,weight='weight',seed=k); lab=np.zeros(N,int)
    for i,cc in enumerate(com): lab[list(cc)]=i
    Acd=Ac.toarray(); cnc=(Acd[a]*Acd[b]).sum(1)
    F2[S]=np.c_[(Xc[a]*Xc[b]).sum(1),(Xc8[a]*Xc8[b]).sum(1),(X1_8[a]*X1_8[b]).sum(1),lab[a]==lab[b],cnc,np.log1p(cnc)]
np.save('feat3.npy',F2)
