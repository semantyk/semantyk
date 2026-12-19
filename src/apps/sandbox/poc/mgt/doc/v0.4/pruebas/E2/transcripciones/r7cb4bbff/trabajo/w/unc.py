import numpy as np, pandas as pd, json, sys
sys.argv=['x','1','1']
exec(open('w/fit.py').read().split("m=int(sys.argv[1])")[0])
zx=pd.read_csv('zona_x.csv').t.values; te=np.concatenate([[0],zx]).astype(float)
preds={}
for f in ['1_1','2_2','1_3']:
    m,k=map(int,f.split('_')); a=np.load(f'w/p_{f}.npy'); p=a[:5]; phi=a[5]
    preds[f]=sim(p,m,k,teval=te)[1][1:]
    # jacobian covariance
    eps=1e-4; r0=resid(p,m,k,phi); J=np.zeros((len(r0),5))
    for i in range(5):
        dp=p.copy(); dp[i]+=eps; J[:,i]=(resid(dp,m,k,phi)-r0)/eps
    C=np.linalg.pinv(J.T@J)
    # sample
    rng=np.random.default_rng(0); S=rng.multivariate_normal(p,C,200)
    Y=np.array([sim(s,m,k,teval=te)[1][1:] for s in S])
    preds[f+'_sd']=Y.std(0)
    print(f, 'peak',preds[f].max(), 'sdrel', np.round(Y.std(0)/preds[f],3))
for a in ['1_1','2_2','1_3']:
    for b in ['1_1','2_2','1_3']:
        if a<b: print(a,b, np.mean(np.abs(preds[a]-preds[b]))/preds[b].max())
np.save('w/preds.npy',preds,allow_pickle=True)
