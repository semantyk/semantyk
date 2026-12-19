import pandas as pd, numpy as np, glob
from scipy.optimize import minimize
from scipy.stats import mannwhitneyu
exec(open('g.py').read().split('# cross-fit')[0])
p2=0.828
def sbmlog(S,f):
    pu,pn,ll,z,theta,p1,rho,idx=pd.read_pickle(f)
    th=np.array([theta[z[idx[a]],z[idx[b]]] for a,b in map(tuple,S)])
    return np.log(th*(1-p1)*p2/((1-th)*rho))
files=sorted(glob.glob('sbm2_*_*_*.pkl'))
auc=lambda a,b: mannwhitneyu(a,b).statistic/len(a)/len(b)
SL=np.array([sbmlog(L,f) for f in files]); SU=np.array([sbmlog(U,f) for f in files]); SN=np.array([sbmlog(N,f) for f in files])
for f,a,b in zip(files,SL,SU): print(f,round(auc(a,b),4))
sl,su,sn=SL.mean(0),SU.mean(0),SN.mean(0); print('avg',round(auc(sl,su),4))
def z(x): return (x-np.r_[sl,su].mean())/np.r_[sl,su].std()
BL=np.column_stack([AL,z(sl)]); BU=np.column_stack([AU,z(su)]); BN=np.column_stack([AN,z(sn)])
rng=np.random.default_rng(1); K=5
for name,cols in [('sbm only',[9]),('all',list(range(10))),('sbm+cn',[0,1,2,9]),('sbm+cn+comm',[0,1,2,6,7,9])]:
    fl=rng.integers(0,K,len(BL)); fu=rng.integers(0,K,len(BU))
    sL=np.zeros(len(BL)); sU=np.zeros(len(BU))
    for k in range(K):
        b=fit(BL[fl!=k][:,cols],BU[fu!=k][:,cols]); sL[fl==k]=score(b,BL[fl==k][:,cols]); sU[fu==k]=score(b,BU[fu==k][:,cols])
    print(name,'cv AUC',round(auc(sL,sU),4))
    if name=='all':
        bfull=fit(BL,BU); print(np.round(bfull,2)); pd.to_pickle((sL,sU,score(bfull,BN),sl,su,sn),'stack.pkl')
