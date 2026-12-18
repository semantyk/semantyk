import numpy as np, pandas as pd
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv')
for d,n in [(lo,'lo'),(hi,'hi')]:
    p=np.polyfit(np.log(d.x),np.log(d.y),1); r=np.log(d.y)-np.polyval(p,np.log(d.x))
    print(n,p,np.exp(p[1]),r.std())
    p2=np.polyfit(np.log(d.x),np.log(d.y),2); r2=np.log(d.y)-np.polyval(p2,np.log(d.x)); print(' quad',p2,r2.std())
