import numpy as np, pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('regimen_bajo.csv'); a=pd.read_csv('regimen_alto.csv')
for d,n in [(b,'bajo'),(a,'alto')]:
    lx,ly=np.log(d.x),np.log(d.y)
    p=np.polyfit(lx,ly,1); r=ly-np.polyval(p,lx)
    p2=np.polyfit(lx,ly,2)
    print(n,p,np.std(r),'quad',p2, np.std(ly-np.polyval(p2,lx)))
    # local slopes in halves
    h=len(lx)//2
    print(' halves',np.polyfit(lx[:h],ly[:h],1)[0],np.polyfit(lx[h:],ly[h:],1)[0])
