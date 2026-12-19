import numpy as np
D=np.load('mix.npz')
def cell(X,W,mode=0):
    cn1=np.minimum(X[:,0],2).astype(int); cn2=np.minimum(X[:,1],5).astype(int); cnb=np.minimum(X[:,2],1).astype(int)
    return W.astype(int)*36+cn1*12+cn2*2+cnb, 72
def hist(c,K,a=0.5):
    h=np.bincount(c,minlength=K)+a; return h/h.sum()
def em(cu,pt,pf,it=500):
    pi=0.5
    for _ in range(it):
        r=pi*pt[cu]/(pi*pt[cu]+(1-pi)*pf[cu]); pi=r.mean()
    return pi,r
cr,K=cell(D['Xr'],D['Wr']); cf,_=cell(D['Xf'],D['Wf']); co,_=cell(D['Xo'],D['Wo']); cn,_=cell(D['Xn'],D['Wn'])
pt=hist(cr,K); pf=hist(cf,K)
pi,r=em(co,pt,pf); print('v2o pi',pi,'Ntrue',pi*len(co))
# fit check on marginals
po=np.bincount(co,minlength=K)/len(co); pm=pi*pt+(1-pi)*pf
def marg(h,f): return np.array([h[[k for k in range(K) if f(k)]].sum() for f in []])
for nm,fn in [('within',lambda k:k//36),('cn1',lambda k:(k%36)//12),('cn2',lambda k:(k%12)//2),('cnb',lambda k:k%2)]:
    g=np.array([fn(k) for k in range(K)])
    print(nm,'obs',np.round(np.bincount(g,weights=po),3),'model',np.round(np.bincount(g,weights=pm),3))
np.save('r_v2o.npy',r)
# F1-optimal selection by expected F1
def bestF1(r,extra_tp=0,extra_true=0):
    o=np.argsort(-r); cs=np.cumsum(r[o]); tot=r.sum()+extra_true
    best=(0,0)
    for k in range(len(r)+1):
        tp=(cs[k-1] if k>0 else 0)+extra_tp; f=2*tp/(k+extra_tp+tot) if k+extra_tp+tot>0 else 0
        if f>best[0]: best=(f,k)
    return best
print('v2o expected F1 alone',bestF1(r))
