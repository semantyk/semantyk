import pandas as pd, networkx as nx, numpy as np
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
E1=load('vista_1.csv');E2=load('vista_2.csv');C=load('candidatos.csv')
nodes=sorted(set().union(*E1,*E2,*C)); idx={n:i for i,n in enumerate(nodes)}; N=len(nodes)
A1=np.zeros((N,N));A2=np.zeros((N,N))
for e in E1: u,v=[idx[x] for x in e]; A1[u,v]=A1[v,u]=1
for e in E2: u,v=[idx[x] for x in e]; A2[u,v]=A2[v,u]=1
d1=A1.sum(1); d2=A2.sum(1)
def feats(pairs):
    X=[]
    for e in pairs:
        u,v=[idx[x] for x in e]
        a1=A1.copy() if False else None
        g1u=A1[u].copy(); g1v=A1[v].copy(); g1u[v]=0; g1v[u]=0
        g2u=A2[u].copy(); g2v=A2[v].copy(); g2u[v]=0; g2v[u]=0
        du1=g1u.sum(); dv1=g1v.sum(); du2=g2u.sum(); dv2=g2v.sum()
        cn11=(g1u*g1v).sum(); cn22=(g2u*g2v).sum(); cn12=(g1u*g2v).sum()+(g2u*g1v).sum()
        w1=1/np.log(np.maximum(d1,2)+1); w2=1/np.log(np.maximum(d2,2)+1)
        aa11=(g1u*g1v*w1).sum(); aa22=(g2u*g2v*w2).sum()
        # V2-only neighbors
        o_u=g2u*(1-g1u); o_v=g2v*(1-g1v)
        X.append([cn11,cn22,cn12,aa11,aa22,np.log1p(du1)+np.log1p(dv1),np.log1p(du2)+np.log1p(dv2),
                  abs(np.log1p(du1)-np.log1p(dv1)), np.log1p(o_u.sum())+np.log1p(o_v.sum()),
                  (du2-du1)/(du2+1)+(dv2-dv1)/(dv2+1), min(du1,dv1), (cn11>0)*1.0, (cn22>0)*1.0])
    return np.array(X,float)
P=list(E1); U=list(E2-E1); Nn=list(C-E1-E2)
XP=feats(P); XU=feats(U); XN=feats(Nn)
np.savez('f.npz',XP=XP,XU=XU,XN=XN)
import pickle; pickle.dump((P,U,Nn),open('pairs.pkl','wb'))
names=['cn11','cn22','cn12','aa11','aa22','ld1','ld2','dld1','lo','exc','mind1','cn11>0','cn22>0']
for i,n in enumerate(names): print(n, XP[:,i].mean().round(3), XU[:,i].mean().round(3), XN[:,i].mean().round(3))
