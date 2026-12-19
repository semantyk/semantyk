import pandas as pd, numpy as np
from scipy.optimize import minimize
exec(open('g.py').read().split('# cross-fit')[0])
sL,sU,AL,AU,AN=pd.read_pickle('scores.pkl')
# calibrate posterior: smooth via isotonic-like binning on cross-fit scores -> fit 1D logistic of L vs U on score
def fit1(a,b):
    X=np.r_[a,b]; y=np.r_[np.ones(len(a)),np.zeros(len(b))]; w=np.r_[np.full(len(a),.5/len(a)),np.full(len(b),.5/len(b))]*len(X)
    def f(t):
        z=t[0]*X+t[1]; return (w*(np.logaddexp(0,z)-y*z)).sum()
    return minimize(f,[1,0]).x
t=fit1(sL,sU); print('calib',t)
pi=0.39
postU=np.clip(pi*np.exp(t[0]*sU+t[1]),0,1)
print('sum postU',postU.sum(),'mean',postU.mean())
# expected F1 vs threshold, including 229 sure
nN_true=0  # ignore N for now
for th in [0.3,0.35,0.4,0.45,0.5,0.55,0.6]:
    sel=postU>th; tp=229+postU[sel].sum(); npos=229+postU.sum()+150
    prec=tp/(229+sel.sum()); rec=tp/npos; print(th,sel.sum(),round(prec,3),round(rec,3),round(2*prec*rec/(prec+rec),3))
pd.to_pickle(postU,'postU.pkl')
