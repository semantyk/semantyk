import os,sys
src=open('model2.py').read().split("ck='ck2")[0]
exec(src)
p=np.load('ck2_0.3_0.25.npy')
mu,a,b,g=unpack(p)
m0=mu[sidx,yr]+a[sidx]*C1+b[sidx]*S1+g[2]*C2+g[3]*S2
i=sidx==0
print(np.round(np.column_stack([mes[i],m0[i],np.where(Anum[i],la[i],np.nan),np.where(Bnum[i],lb[i]-np.where(yr[i]==1,g[8],g[7]),np.nan)]),2))
print(mu[0])
print(nll(p))
for av,bv in [(-0.3,-0.1),(-0.6,-0.2)]:
    q=p.copy(); q[2*S]=av; q[3*S]=bv; print(av,bv,nll(q))
r,t,L=rowll(p); q=p.copy(); q[2*S]=-0.6; q[3*S]=-0.2; r2,_,_=rowll(q)
print(np.round(np.column_stack([mes[i],r[i],r2[i]]),2))
