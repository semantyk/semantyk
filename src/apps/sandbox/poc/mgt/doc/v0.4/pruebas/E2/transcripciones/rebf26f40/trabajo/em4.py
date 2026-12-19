import numpy as np
D=np.load('mix.npz'); Co=np.load('co.npz')
Wr=(Co['Cr']>=0.5).astype(int); Wo=(Co['Co']>=0.5).astype(int); Wf=(Co['Cf']>=0.5).astype(int)
def cell(X,W):
    cn1=np.minimum(X[:,0],2).astype(int); cn2=np.minimum(X[:,1],4).astype(int); cnb=np.minimum(X[:,2],1).astype(int)
    hi=(X[:,7]>np.median(D['Xr'][:,7])).astype(int)
    return ((W*3+cn1)*5+cn2)*2+cnb, 60
def hist(c,K,a=0.5):
    h=np.bincount(c,minlength=K)+a; return h/h.sum()
cr,K=cell(D['Xr'],Wr); cf,_=cell(D['Xf'],Wf); co,_=cell(D['Xo'],Wo)
pt=hist(cr,K); pf=hist(cf,K)
pi=0.5
for _ in range(1000):
    r=pi*pt[co]/(pi*pt[co]+(1-pi)*pf[co]); pi=r.mean()
print('pi',pi,pi*len(co))
po=np.bincount(co,minlength=K)/len(co); pm=pi*pt+(1-pi)*pf
for nm,fn in [('within',lambda k:k//30),('cn1',lambda k:(k%30)//10),('cn2',lambda k:(k%10)//2),('cnb',lambda k:k%2)]:
    g=np.array([fn(k) for k in range(K)])
    print(nm,'obs',np.round(np.bincount(g,weights=po),3),'model',np.round(np.bincount(g,weights=pm),3))
print('chi2-ish', (len(co)*(po-pm)**2/np.maximum(pm,1e-9)).sum())
np.save('r_v2o_b.npy',r)
