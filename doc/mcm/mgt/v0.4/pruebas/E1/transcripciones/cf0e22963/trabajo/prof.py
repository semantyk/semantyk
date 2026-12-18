import os,sys
src=open('model3.py').read().split("ck='ck4")[0]
exec(src)
p=np.load('ck4_0.3_0.25.npy')
tot=np.exp(2*p[4*S+5])+np.exp(2*p[4*S+6])
for sb in [0.001,0.02,0.04,0.06,0.08,0.1]:
    sa=np.sqrt(max(tot-sb**2,1e-6)); q=p.copy(); q[4*S+5]=np.log(sa); q[4*S+6]=np.log(sb)
    print(sb,round(sa,4),nll(q))
