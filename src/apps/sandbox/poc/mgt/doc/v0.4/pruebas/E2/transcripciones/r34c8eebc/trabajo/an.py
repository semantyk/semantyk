import numpy as np, pandas as pd
b=pd.read_csv('bajo.csv');a=pd.read_csv('alto.csv')
for d in (b,a):
    lx=np.log(d.x.values);ly=np.log(d.y.values)
    s=np.diff(ly)/np.diff(lx); print(np.round(s,3))
    print(np.polyfit(lx,ly,2))
