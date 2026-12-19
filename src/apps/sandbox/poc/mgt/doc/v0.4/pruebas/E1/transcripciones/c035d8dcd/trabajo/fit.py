import numpy as np, pandas as pd
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv')
for d,n in [(lo,'lo'),(hi,'hi')]:
    lx,ly=np.log(d.x),np.log(d.y)
    p1=np.polyfit(lx,ly,1); p2=np.polyfit(lx,ly,2)
    r1=ly-np.polyval(p1,lx); r2=ly-np.polyval(p2,lx)
    print(n,p1,r1.std(),p2,r2.std())
    # local slopes in thirds
    k=len(lx)//3
    for i in range(3):
        s=slice(i*k,(i+1)*k if i<2 else None)
        print('  ',np.polyfit(lx[s],ly[s],1))
