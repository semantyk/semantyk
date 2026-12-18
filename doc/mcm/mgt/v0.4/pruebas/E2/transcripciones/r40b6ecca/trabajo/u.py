import numpy as np
exec(open('t.py').read().split("tot=0")[0])
AU=np.maximum(A1,A2); MU=AU@AU
cuT=MU[PU,PV];cuR=MU[U,V];cuC=MU[CU,CV]
print('none union CN',np.bincount(cuC[mN].astype(int))[:10]/mN.sum())
print('rand union CN',np.bincount(cuR.astype(int))[:10]/len(cuR))
print('true union CN',np.bincount(cuT.astype(int))[:10]/len(cuT))
i=np.where(mN&(cC==0))[0]; print('c22=0 none: c11',c11C[i],'cU',cuC[i],'intra',iC[i])
# distance in V2
import networkx as nx
