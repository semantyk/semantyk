import numpy as np,pandas as pd
lo=pd.read_csv('regimen_bajo.csv');hi=pd.read_csv('regimen_alto.csv')
for d,n in [(lo,'lo'),(hi,'hi')]:
    lx=np.log(d.x);ly=np.log(d.y)
    p1=np.polyfit(lx,ly,1);p2=np.polyfit(lx,ly,2)
    r1=ly-np.polyval(p1,lx);r2=ly-np.polyval(p2,lx)
    print(n,p1,r1.std(),p2,r2.std())
    # local slopes in halves
    m=len(lx)//2
    print(' slopes halves',np.polyfit(lx[:m],ly[:m],1)[0],np.polyfit(lx[m:],ly[m:],1)[0])
