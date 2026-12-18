import numpy as np,pandas as pd
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv')
for d in (b,a):
    lx=np.log(d.x.values);ly=np.log(d.y.values)
    # local slope via quadratic fit in windows
    for i in range(0,len(lx)-6,4):
        p=np.polyfit(lx[i:i+7],ly[i:i+7],1);print(round(np.exp(lx[i:i+7].mean()),3),round(p[0],3))
    print(np.polyfit(lx,ly,2))
