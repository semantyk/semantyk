import os,sys
src=open('model2.py').read().split("ck='ck2")[0].split("ck='ck3")[0]
exec(src)
p=np.load('ck3_0.3_0.25.npy')
mu,a,b,g=unpack(p)
m0=mu[sidx,yr]+a[sidx]*C1+b[sidx]*S1+g[2]*C2+g[3]*S2
r,t,L=rowll(p); w=np.exp(L-L.max(1,keepdims=True))*gh_w; w/=w.sum(1,keepdims=True)
Et=(w*t).sum(1); res=Et-m0
obs=(Anum|Bnum)
R=res.reshape(S,24); O=obs.reshape(S,24)
for lag in [1,2,3,6,12]:
    x=[];y=[]
    for s in range(S):
        for m in range(24-lag):
            if O[s,m] and O[s,m+lag]: x.append(R[s,m]); y.append(R[s,m+lag])
    print(lag,len(x),np.corrcoef(x,y)[0,1])
