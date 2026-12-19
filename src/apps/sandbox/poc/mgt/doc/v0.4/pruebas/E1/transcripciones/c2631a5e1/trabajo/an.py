import numpy as np, pandas as pd
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
for D,n in [(A,'A'),(B,'B')]:
    L=D.L.values;y=D.y.values
    p=np.polyfit(np.log(L),np.log(y),1);print(n,'powerlaw',p)
    # local exponents
    le=np.diff(np.log(y))/np.diff(np.log(L));print(n,'local exp',np.round(le,3))
    print(n,'y/L',np.round(y/L,3))
p=np.polyfit(B.L,B.y,1);print('B lin',p, 'resid%',np.round((B.y-np.polyval(p,B.L))/B.y*100,2))
p=np.polyfit(B.L,B.y,2);print('B quad',p)
p=np.polyfit(A.L,A.y,2);print('A quad',p,np.round((A.y-np.polyval(p,A.L))/A.y*100,2))
p=np.polyfit(A.L,A.y,3);print('A cub',p,np.round((A.y-np.polyval(p,A.L))/A.y*100,2))
