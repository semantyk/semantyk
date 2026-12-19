import numpy as np, pandas as pd
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv')
for D in (L,R):
    lx,ly=np.log(D.x),np.log(D.y)
    for deg in (1,2):
        c=np.polyfit(lx,ly,deg); r=ly-np.polyval(c,lx)
        print(deg,c,'chi2',np.sum((r/.01)**2),len(lx)-deg-1)
