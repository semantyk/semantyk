import pandas as pd, numpy as np, networkx as nx, pickle
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
E1=load('vista_1.csv');E2=load('vista_2.csv');C=load('candidatos.csv')
nodes=sorted(set().union(*E1,*E2,*C)); idx={n:i for i,n in enumerate(nodes)}; N=len(nodes)
def adj(E):
    A=np.zeros((N,N))
    for e in E: u,v=[idx[x] for x in e]; A[u,v]=A[v,u]=1
    return A
A1=adj(E1); A2o=adj(E2-E1)
lab0=pickle.load(open('lab.pkl','rb'))
# remap to big communities only
labs=np.array([lab0[n] for n in nodes]); big=[c for c in np.unique(labs) if (labs==c).sum()>5]
K=len(big); z=np.array([big.index(l) if l in big else -1 for l in labs])
p1=0.586;p2=0.828;f=0.017
for it in range(10):
    # assign unknowns randomly first
    if it==0:
        for i in np.where(z<0)[0]: z[i]=np.argmax([A2o[i,z==k].sum() for k in range(K)])
    Z=np.eye(K)[z]; sz=Z.sum(0)
    E1c=Z.T@A1@Z; E2c=Z.T@A2o@Z
    npairs=np.outer(sz,sz)-np.diag(sz)
    q1=np.clip(E1c/npairs,1e-4,0.99)           # prob in V1
    q2=np.clip(E2c/np.maximum(npairs-E1c,1),1e-4,0.99)  # prob in V2only given not in V1
    # node reassignment
    L1=A1@Z; L2=A2o@Z; # counts to each block
    ll=L1@np.log(q1).T + (Z.sum(0)[None,:]-L1-L2)@np.log(1-q1-0*q1).T*0
    ll=L1@np.log(q1).T + L2@np.log((1-q1)*q2).T + (sz[None,:]-L1-L2)@np.log((1-q1)*(1-q2)).T
    znew=ll.argmax(1)
    ch=(znew!=z).sum(); z=znew; print(it,'changed',ch)
    if ch==0: break
Z=np.eye(K)[z]; sz=Z.sum(0); print(sz)
np.save('z.npy',z)
