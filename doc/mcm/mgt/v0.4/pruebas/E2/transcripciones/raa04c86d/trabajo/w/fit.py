import pandas as pd, numpy as np
from scipy.optimize import minimize
d=pd.read_csv('/tmp/e2/raa04c86d/objetos.csv');t=pd.crosstab(d.cat_A,d.cat_B)
O=t.values.astype(float);N=O.sum();nA,nB=O.shape
A=list(t.index);B=list(t.columns)
def fit(S):
    idx=np.argwhere(S)
    def unpack(p):
        ea=1/(1+np.exp(-p[0]));eb=1/(1+np.exp(-p[1]))
        w=np.exp(p[2:]);T=np.zeros((nA,nB));T[S]=w;T/=T.sum()
        return ea,eb,T
    def model(p):
        ea,eb,T=unpack(p)
        rA=T.sum(1);rB=T.sum(0)
        P=(1-ea)*(1-eb)*T+(1-ea)*eb*rA[:,None]/nB+ea*(1-eb)*rB[None,:]/nA+ea*eb/(nA*nB)
        return P
    def nll(p):
        P=model(p);return -(O*np.log(P)).sum()
    p0=np.concatenate([[-1.5,-1.5],np.log(O[S]+1)])
    r=minimize(nll,p0,method='L-BFGS-B')
    return r.fun,unpack(r.x),model(r.x)
S=O>0
# initial support: cells strongly above row/col median
S=np.zeros_like(O,bool)
for i in range(nA):
    for j in range(nB):
        e=np.median(O[i])*np.median(O[:,j])/np.median(O)
        S[i,j]=O[i,j]>e+4*np.sqrt(e)+5
print([(A[i],B[j],int(O[i,j])) for i,j in np.argwhere(S)])
# ensure each col/row has support
for j in range(nB):
    if not S[:,j].any(): print('col empty',B[j])
for i in range(nA):
    if not S[i].any(): print('row empty',A[i])
f,(ea,eb,T),P=fit(S)
print('nll',f,'ea',ea,'eb',eb)
# greedy add/remove by LRT
import itertools
while True:
    best=None
    for i in range(nA):
        for j in range(nB):
            if S[i,j]: continue
            S2=S.copy();S2[i,j]=True
            f2=fit(S2)[0]
            if best is None or f2<best[0]: best=(f2,i,j)
    print('best add',A[best[1]],B[best[2]],'dLL',f-best[0],int(O[best[1],best[2]]))
    if f-best[0]>5:
        S[best[1],best[2]]=True;f=best[0]
    else: break
f,(ea,eb,T),P=fit(S)
print('ea',ea,'eb',eb)
# removal test
for i,j in np.argwhere(S):
    S2=S.copy();S2[i,j]=False
    if S2[i].any() and S2[:,j].any():
        print('rm',A[i],B[j],'dLL',fit(S2)[0]-f,int(O[i,j]),round(T[i,j]*N,1))
np.save('/tmp/e2/raa04c86d/w/S.npy',S)
