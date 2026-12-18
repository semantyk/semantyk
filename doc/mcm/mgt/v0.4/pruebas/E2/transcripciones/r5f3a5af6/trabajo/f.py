import pandas as pd, numpy as np
L,U,N,XL,XU,XN,names=pd.read_pickle('feats.pkl')
FL,FU,FN,rp=pd.read_pickle('cf.pkl')
for nm,X in [('L',XL),('U',XU),('N',XN)]:
    cu=X[:,0]+X[:,1]+X[:,2]; print(nm,'unioncn0',np.mean(cu==0),'c11+c12==0',np.mean(X[:,0]+X[:,1]==0), 'c22==0',np.mean(X[:,2]==0))
print(pd.Series(XN[:,0]+XN[:,1]+XN[:,2]).value_counts().sort_index().head(10))
