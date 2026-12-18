import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); zx=pd.read_csv('zona_x.csv').x.values
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values; z=d.z.values
def Hw(K,wz,zz,wp,zp,x):
    s=1j*x
    return K*(1+2*zz*s/wz+(s/wz)**2)/(1+2*zp*s/wp+(s/wp)**2)
def chi(h): return np.sum(((np.log(abs(h))-np.log(y))/0.01)**2)+np.sum(((np.angle(h)-z)/(0.01*abs(z)))**2)
c=[(0.6,40/np.sqrt(2),0.25,40,3),(0.6,28,0.25,40,3),(0.6,28.28,0.25,40,3),(0.6,np.sqrt(800),0.25,40,3)]
for t in c: print(t, chi(Hw(*t,x)))
# poles real 7 and 230 etc
def Hp(K,wz,zz,p1,p2,x):
    s=1j*x; return K*(1+2*zz*s/wz+(s/wz)**2)/((1+s/p1)*(1+s/p2))
for t in [(0.6,28,0.25,7,230),(0.6,np.sqrt(7*230/2),0.25,7,230),(0.6,np.sqrt(1600/2),0.25,40*(3-np.sqrt(8)),40*(3+np.sqrt(8)))]:
    print('poles',t,chi(Hp(*t,x)))
