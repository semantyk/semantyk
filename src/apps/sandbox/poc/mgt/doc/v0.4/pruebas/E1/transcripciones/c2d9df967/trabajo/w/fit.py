import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA=A.L.values.astype(float);yA=A.y.values;LB=B.L.values.astype(float);yB=B.y.values
def fit(f,p0,L,y,name):
    r=least_squares(lambda p: np.log(f(L,p))-np.log(y),p0,max_nfev=20000)
    res=np.log(f(L,r.x))-np.log(y)
    print(name,np.round(r.x,4),'rms%',round(100*np.sqrt(np.mean(res**2)),3),'chi2/n',round(np.sum((res/0.005)**2)/len(y),2))
    return r.x
pw=lambda L,p:p[0]*L**p[1]
pA=fit(pw,[2,1.7],LA,yA,'A pow')
fit(lambda L,p:p[0]*L**p[1]*(1+p[2]/L),[2,1.7,0],LA,yA,'A pow corr')
fit(lambda L,p:p[0]*L**2+p[1]*L+p[2],[1,1,0],LA,yA,'A quad')
fit(pw,[50,1],LB,yB,'B pow')
fit(lambda L,p:p[0]*L+p[1],[50,0],LB,yB,'B lin')
fit(lambda L,p:p[0]*L**p[1]*(1+p[2]/L),[50,1,0],LB,yB,'B pow corr')
print('A pow at zone', np.round(pw(np.arange(30,151,10),pA),1))
