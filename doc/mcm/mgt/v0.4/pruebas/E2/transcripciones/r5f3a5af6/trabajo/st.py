import pandas as pd, numpy as np, glob, sys
from scipy.stats import mannwhitneyu
exec(open('g.py').read().split('# cross-fit')[0])
auc=lambda a,b: mannwhitneyu(a,b).statistic/len(a)/len(b)
Ks=[int(x) for x in sys.argv[1].split(',')]; MODES=sys.argv[2].split(',')
feats={}
for K in Ks:
    for mode in ['sbm','dc']:
        pass
    for mode in MODES:
        d={}
        for k in range(5): d.update(pd.read_pickle(f'hon_{k}_{K}.pkl')[mode][0])
        hl=np.array([d[e] for e in L]); hu=np.array([d[e] for e in U]); feats[(K,mode)]=(hl,hu)
        print(K,mode,'honest AUC',round(auc(hl,hu),4))
hl=np.mean([v[0] for v in feats.values()],0); hu=np.mean([v[1] for v in feats.values()],0); print('avg',round(auc(hl,hu),4))
hld=np.mean([v[0] for k,v in feats.items() if k[1]=='dc'],0); hud=np.mean([v[1] for k,v in feats.items() if k[1]=='dc'],0)
mu,sd=np.r_[hl,hu].mean(),np.r_[hl,hu].std()
BL=np.column_stack([AL,(hl-mu)/sd]); BU=np.column_stack([AU,(hu-mu)/sd])
rng=np.random.default_rng(1)
for name,cols in [('sbm',[9]),('all',list(range(10))),('cn+comm',list(range(9)))]:
    aucs=[]
    for rep in range(3):
        fl=rng.integers(0,5,len(BL)); fu=rng.integers(0,5,len(BU)); sL=np.zeros(len(BL)); sU=np.zeros(len(BU))
        for k in range(5):
            b=fit(BL[fl!=k][:,cols],BU[fu!=k][:,cols]); sL[fl==k]=score(b,BL[fl==k][:,cols]); sU[fu==k]=score(b,BU[fu==k][:,cols])
        aucs.append(auc(sL,sU))
    print(name,'cv AUC',np.round(aucs,4))
    if name=='all': pd.to_pickle((sL,sU),'hstack.pkl'); print(np.round(fit(BL,BU),2))
