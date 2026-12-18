import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv')
for d,n in [(lo,'lo'),(hi,'hi')]:
    lx,ly=np.log(d.x),np.log(d.y)
    p=np.polyfit(lx,ly,1); r=ly-np.polyval(p,lx)
    p2=np.polyfit(lx,ly,2); r2=ly-np.polyval(p2,lx)
    print(n,p,np.std(r),'quad',p2,np.std(r2))
    # local slopes in halves
    m=len(lx)//2
    print(' halves',np.polyfit(lx[:m],ly[:m],1)[0],np.polyfit(lx[m:],ly[m:],1)[0])
