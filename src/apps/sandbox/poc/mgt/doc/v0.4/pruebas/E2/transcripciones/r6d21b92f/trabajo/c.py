import pandas as pd, numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.optimize import minimize
rng=np.random.default_rng(0)
v1=pd.read_csv('vista_1.csv'); v2=pd.read_csv('vista_2.csv'); c=pd.read_csv('candidatos.csv')
f=lambda d:set(frozenset(x) for x in zip(d.u,d.v))
E1,E2,C=f(v1),f(v2),f(c)
nodes=sorted(set().union(*E1,*E2,*C)); idx={n:i for i,n in enumerate(nodes)}; N=len(nodes)
pairs=sorted(E1|E2|C,key=lambda e:sorted(e)); P=np.array([[idx[x] for x in sorted(e)] for e in pairs])
in1=np.array([e in E1 for e in pairs]); in2=np.array([e in E2 for e in pairs]); inc=np.array([e in C for e in pairs])
K=5; fold=rng.integers(0,K,len(pairs))
def adj(mask):
    A=sp.coo_matrix((np.ones(mask.sum()),(P[mask,0],P[mask,1])),shape=(N,N)); A=(A+A.T).tocsr(); return A
def emb(A,k=16):
    d=np.asarray(A.sum(1)).ravel()+1e-9; Dm=sp.diags(1/np.sqrt(d)); M=Dm@A@Dm
    w,V=eigsh(M,k=k,which='LA'); X=V*w; X/=np.linalg.norm(X,axis=1,keepdims=True)+1e-12; return X
F=np.zeros((len(pairs),10))
for k in range(K):
    o=fold==k
    A1=adj(in1&~o); A2=adj(in2&~o)
    X1=emb(A1); X2=emb(A2)
    S=np.where(o)[0]; a=P[S,0]; b=P[S,1]
    A1s=A1.toarray(); A2s=A2.toarray()
    d1=A1s.sum(1); d2=A2s.sum(1)
    cn1=(A1s[a]*A1s[b]).sum(1); cn2=(A2s[a]*A2s[b]).sum(1)
    aa1=(A1s[a]*A1s[b]/np.log(d1+2)).sum(1); aa2=(A2s[a]*A2s[b]/np.log(d2+2)).sum(1)
    F[S]=np.c_[cn1,cn2,aa1,aa2,(X1[a]*X1[b]).sum(1),(X2[a]*X2[b]).sum(1),np.log1p(d1[a])+np.log1p(d1[b]),np.log1p(d2[a])+np.log1p(d2[b]),np.log1p(cn1),np.log1p(cn2)]
np.savez('feat.npz',F=F,P=P,in1=in1,in2=in2,inc=inc)
names=['cn1','cn2','aa1','aa2','cos1','cos2','ld1','ld2','lcn1','lcn2']
for nm,m in [('both',in1&in2),('1only',in1&~in2),('2only',in2&~in1),('none',inc&~in1&~in2)]:
    print(nm,m.sum(),np.round(F[m].mean(0),3))
