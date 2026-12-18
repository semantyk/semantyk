import sys,json;sys.path.insert(0,'/tmp/e1/c45c8f7db/work');import model2 as M,numpy as np
p=np.load('/tmp/e1/c45c8f7db/work/p_sa03.npy'); k=np.exp(p[4:6])
E=np.load('/tmp/e1/c45c8f7db/resp1.json.E.npy')
v=np.full((M.S,M.T),np.nan)
for i in range(M.S):
    for t in range(M.T):
        vals=[]
        if M.hasA[i,t]: vals.append(np.exp(M.aval[i,t]))
        elif M.and_[i,t]: vals.append(0.005)
        if M.hasB[i,t]: vals.append(np.exp(M.bval[i,t])/k[M.yr[t]])
        elif M.bcen[i,t]: vals.append(0.0016/k[M.yr[t]]/2)
        if vals: v[i,t]=np.mean(vals)
    idx=np.arange(M.T); ok=~np.isnan(v[i]); v[i]=np.interp(idx,idx[ok],v[i][ok])
simple=np.array([[v[i,:12].mean(),v[i,12:].mean()] for i in range(M.S)])
mod=np.array([[E[i,:12].mean(),E[i,12:].mean()] for i in range(M.S)])
rd=np.abs(simple/mod-1); print('mean rel diff simple vs model',rd.mean()); 
for i in np.argsort(-rd.max(1))[:6]: print(M.sites[i],simple[i].round(5),mod[i].round(5))
hi=mod.min(1)>0.005
print('hi sites',hi.sum(),'rel diff',rd[hi].mean())
# posterior sd of annual mean via sampling from marginals is approximate; skip
