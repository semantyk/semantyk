import pandas as pd, networkx as nx, numpy as np, random
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
E1=load('vista_1.csv');E2=load('vista_2.csv');C=load('candidatos.csv')
nodes=sorted(set().union(*E1,*E2,*C))
idx={n:i for i,n in enumerate(nodes)}; N=len(nodes)
A1=np.zeros((N,N));A2=np.zeros((N,N))
for e in E1:
    u,v=[idx[x] for x in e]; A1[u,v]=A1[v,u]=1
for e in E2:
    u,v=[idx[x] for x in e]; A2[u,v]=A2[v,u]=1
d1=A1.sum(1);d2=A2.sum(1)
B=A1*A2  # both
O2=A2-B  # v2 only
def F(pairs):
    out=[]
    for e in pairs:
        u,v=[idx[x] for x in e]
        a1u=A1[u].copy();a1v=A1[v].copy();a1u[v]=0;a1v[u]=0
        a2u=A2[u].copy();a2v=A2[v].copy();a2u[v]=0;a2v[u]=0
        bu=a1u*a2u; bv=a1v*a2v
        du1=a1u.sum();dv1=a1v.sum();du2=a2u.sum();dv2=a2v.sum()
        cn1=(a1u*a1v).sum(); cn2=(a2u*a2v).sum(); cnb=(bu*bv).sum()
        un_u=np.maximum(a1u,a2u);un_v=np.maximum(a1v,a2v)
        cnu=(un_u*un_v).sum()
        w=1/np.log(np.maximum(d2,2)+1)
        aa2=(a2u*a2v*w).sum()
        # fraction of u's v2-neighbors confirmed in v1 (node reliability)
        ru=(bu.sum()+1)/(du2+2); rv=(bv.sum()+1)/(dv2+2)
        jac2=cn2/max(1,(np.maximum(a2u,a2v)).sum())
        out.append([cn1,cn2,cnb,cnu,aa2,jac2,np.log1p(du1*dv1),np.log1p(du2*dv2),np.log1p(min(du2,dv2)),np.log1p(max(du2,dv2)),ru*rv,min(ru,rv),
                    float(cn1>0),float(cn2>0),float(cnb>0),np.log1p(cn2),np.log1p(cnu)])
    return np.array(out)
names='cn1 cn2 cnb cnu aa2 jac2 ld1 ld2 mind2 maxd2 rr minr cn1>0 cn2>0 cnb>0 lcn2 lcnu'.split()
