import numpy as np, pandas as pd
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv')
for d,n in [(lo,'lo'),(hi,'hi')]:
    lx,ly=np.log(d.x),np.log(d.y)
    p=np.polyfit(lx,ly,1); r=ly-np.polyval(p,lx)
    p2=np.polyfit(lx,ly,2)
    print(n,len(d),p,'rms',r.std(),'quad',p2, 'xrange',d.x.min(),d.x.max())
    # local slopes
    k=len(d)//4
    for i in range(4):
        s=slice(i*k,(i+1)*k if i<3 else None)
        print('  slope',np.polyfit(lx[s],ly[s],1)[0])
