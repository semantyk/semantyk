import numpy as np
exec(open('d.py').read().split('for cols,nm')[0])
F2=np.load('feat2.npy'); FF=np.c_[F,F2]
for nm,X in [('base',feats(F,list(range(10)))),('plus',np.c_[feats(F,list(range(10))),F2,F2[:,:3]**2])]:
    m=in2; Xm=X[m]; y=in1[m].astype(float)
    rng=np.random.default_rng(1); fo=rng.integers(0,5,m.sum()); g=np.zeros(m.sum())
    for k in range(5):
        pr,_=fit(Xm[fo!=k],y[fo!=k]); g[fo==k]=pr(Xm[fo==k])
    print(nm,'ll',-(y*np.log(g)+(1-y)*np.log(1-g)).mean())
