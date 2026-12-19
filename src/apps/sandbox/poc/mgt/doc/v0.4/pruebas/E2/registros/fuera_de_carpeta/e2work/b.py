import numpy as np, pandas as pd
exec(open('/tmp/e2work/a.py').read().split("res={}")[0])
rng=np.random.default_rng(0)
W={pop:np.array([g[(g.edad==a)&(g.severidad==s)].proporcion.item() for a,s in subs]) for pop,g in P.groupby('poblacion')}
samples={}
for t in [0,1]:
    A,b,N=build(t)
    pinv=np.linalg.pinv(A); p_ls=pinv@b
    u,sv,vt=np.linalg.svd(A); ns=vt[-1]
    # noise in b: var approx N*m(1-m)
    m=b/N; covb=np.diag(N*m*(1-m))
    cov_p=pinv@covb@pinv.T
    L=np.linalg.cholesky(cov_p+1e-12*np.eye(6))
    out=[]
    while len(out)<200000:
        k=200000
        d=(L@rng.standard_normal((6,k))).T
        lam=rng.uniform(-3,3,k)
        p=p_ls+d+lam[:,None]*ns
        ok=np.all((p>=0)&(p<=1),axis=1)
        out.extend(p[ok])
    samples[t]=np.array(out[:200000])
    print(t,'p_ls',np.round(p_ls,4),'ns',np.round(ns,3))
    print(' post mean',np.round(samples[t].mean(0),4),'sd',np.round(samples[t].std(0),4))
# pair arms independent
d=samples[1]-samples[0]
print('subgroup ATE mean',np.round(d.mean(0),4))
out={}
for k,w in W.items():
    e=d@w
    out[k]=(np.mean(e),np.median(e),np.std(e))
    print(k,np.round(out[k],4))
np.save('/tmp/e2work/flat.npy',out)
