import numpy as np
D=np.load('mix.npz'); Co=np.load('co.npz'); Q=np.load('cnc.npz')
Wr=(Co['Cr']>=0.5).astype(int); Wo=(Co['Co']>=0.5).astype(int); Wf=(Co['Cf']>=0.5).astype(int)
def cell(X,W,c):
    cc=np.minimum(c,4).astype(int); cn2=np.minimum(X[:,1],3).astype(int); cnb=np.minimum(X[:,2],1).astype(int)
    return ((W*5+cc)*4+cn2)*2+cnb, 80
def hist(c,K,a=0.3):
    h=np.bincount(c,minlength=K)+a; return h/h.sum()
cr,K=cell(D['Xr'],Wr,Q['r']); cf,_=cell(D['Xf'],Wf,Q['f']); co,_=cell(D['Xo'],Wo,Q['o'])
pt=hist(cr,K); pf=hist(cf,K)
pi=0.5
for _ in range(1000):
    r=pi*pt[co]/(pi*pt[co]+(1-pi)*pf[co]); pi=r.mean()
print('pi',pi,pi*len(co))
po=np.bincount(co,minlength=K)/len(co); pm=pi*pt+(1-pi)*pf
g=(np.arange(K)%40)//8
print('cnc obs',np.round(np.bincount(g,weights=po),3),'model',np.round(np.bincount(g,weights=pm),3))
print('chi2', (len(co)*(po-pm)**2/np.maximum(pm,1e-9)).sum())
np.save('r_v2o_d.npy',r)
