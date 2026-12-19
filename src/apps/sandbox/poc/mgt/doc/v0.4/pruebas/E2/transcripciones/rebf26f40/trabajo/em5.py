import numpy as np, sys
D=np.load('mix.npz'); R=np.load('rate.npz')
edges=[-99,-5.6,-4.5,-2.8,-2.3,99]
def cell(X,Rt):
    b=np.digitize(Rt,edges[1:-1])
    cn1=np.minimum(X[:,0],2).astype(int); cn2=np.minimum(X[:,1],4).astype(int); cnb=np.minimum(X[:,2],1).astype(int)
    return ((b*3+cn1)*5+cn2)*2+cnb, 5*30
def hist(c,K,a=0.3):
    h=np.bincount(c,minlength=K)+a; return h/h.sum()
cr,K=cell(D['Xr'],R['Rr']); cf,_=cell(D['Xf'],R['Rf']); co,_=cell(D['Xo'],R['Ro'])
pt=hist(cr,K); pf=hist(cf,K)
pi=0.5
for _ in range(1000):
    r=pi*pt[co]/(pi*pt[co]+(1-pi)*pf[co]); pi=r.mean()
print('pi',pi,pi*len(co))
po=np.bincount(co,minlength=K)/len(co); pm=pi*pt+(1-pi)*pf
g=np.arange(K)//30
print('rate bin obs',np.round(np.bincount(g,weights=po),3),'model',np.round(np.bincount(g,weights=pm),3))
g=(np.arange(K)%30)//10
print('cn1 obs',np.round(np.bincount(g,weights=po),3),'model',np.round(np.bincount(g,weights=pm),3))
print('chi2', (len(co)*(po-pm)**2/np.maximum(pm,1e-9)).sum())
np.save('r_v2o_c.npy',r)
