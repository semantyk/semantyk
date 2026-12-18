import numpy as np, pandas as pd, json, sys
sys.argv=['x','1','1']
exec(open('w/fit.py').read().split("m=int(sys.argv[1])")[0])
zx=pd.read_csv('zona_x.csv').t.values; te=np.concatenate([[0],zx]).astype(float)
preds={}
for f in ['1_1','2_2','1_3']:
    m,k=map(int,f.split('_')); a=np.load(f'w/p_{f}.npy'); p=a[:5]
    preds[f]=sim(p,m,k,teval=te)[1][1:]
    tt,act,cum,X=sim(p,m,k,tmax=72); print(f, np.round(act[66:73]), 'peak', round(preds[f].max()))
for a in ['1_1','2_2','1_3']:
    for b in ['1_1','2_2','1_3']:
        if a<b: print(a,b, round(np.mean(np.abs(preds[a]-preds[b]))/preds[b].max(),4))
np.save('w/preds.npy',preds,allow_pickle=True)
