import pandas as pd,numpy as np
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c0fc1a3d0/fuente_A.csv');B=pd.read_csv('/tmp/e1/c0fc1a3d0/fuente_B.csv')
La,ya=A.L.values.astype(float),A.y.values;Lb,yb=B.L.values.astype(float),B.y.values
Lx=np.arange(30,151,10.)
def cr(L,lc,a,m,b,n): return np.exp(lc+a*np.log(L)-(a-m)/n*np.log1p((L/b)**n))
def run(fix):
    names=['lc','a','m','b','n'];p0=dict(lc=0.75,a=1.73,m=1.0,b=60,n=2)
    free=[k for k in names if k not in fix]
    def full(p):
        d=dict(fix);d.update(dict(zip(free,p)));return [d[k] for k in names]
    def res(p):
        q=full(p);return np.log(np.concatenate([cr(La,*q)/ya,cr(Lb,*q)/yb]))/0.005
    r=least_squares(res,[p0[k] for k in free])
    q=full(r.x); J=r.jac; cov=np.linalg.inv(J.T@J)
    pr=cr(Lx,*q)
    # pred uncertainty
    G=[];eps=1e-5
    for i in range(len(r.x)):
        dp=r.x.copy();dp[i]+=eps;G.append((np.log(cr(Lx,*full(dp)))-np.log(pr))/eps)
    G=np.array(G).T;sd=np.sqrt(np.einsum('ij,jk,ik->i',G,cov,G))
    print(fix,'chi2',round(2*r.cost,1),dict(zip(free,np.round(r.x,3))),'sd',np.round(np.sqrt(np.diag(cov)),3))
    print('  pred',np.round(pr,0),' relsd%',np.round(100*sd,1))
    return pr
P={}
P['all']=run({})
P['m1']=run({'m':1.0})
P['a74m1']=run({'a':1.75,'m':1.0})
P['a74m1n15']=run({'a':1.75,'m':1.0,'n':1.5})
import json;json.dump({k:list(v) for k,v in P.items()},open('/tmp/e1/c0fc1a3d0/w/preds.json','w'))
