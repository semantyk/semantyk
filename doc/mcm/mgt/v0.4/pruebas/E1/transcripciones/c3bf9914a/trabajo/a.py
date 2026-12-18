import numpy as np, pandas as pd
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv')
for d in (b,a):
    lx=np.log(d.x.values);ly=np.log(d.y.values)
    # local slopes via windowed fits
    n=len(lx)
    for i in range(0,n-8,4):
        p=np.polyfit(lx[i:i+8],ly[i:i+8],1);print(round(np.exp(lx[i+4]),3),round(p[0],3))
    print(np.polyfit(lx,ly,2))
