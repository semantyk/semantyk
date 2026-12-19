import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv')
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values
z=pd.read_csv('zona_x.csv').x.values
def m(p,x):
    lA,a,lB,b,n=p
    return np.logaddexp(n*(lA-a*np.log(x)),n*(lB-b*np.log(x)))/n
r=least_squares(lambda p:m(p,x)-np.log(y),[0.96,1.75,1.83,0.68,0.42])
print(r.x)
pd.DataFrame({'x':z,'y':np.exp(m(r.x,z))}).to_csv('respuesta.csv',index=False,float_format='%.6g')
