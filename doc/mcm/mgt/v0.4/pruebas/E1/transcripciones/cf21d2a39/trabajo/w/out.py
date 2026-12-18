import numpy as np, pandas as pd
p=np.load('w/p_q11mp.npy'); zx=pd.read_csv('zona_x.csv').x.values
K,lt,zz,lp,zp=p; s=1j*zx
f=K*(1+2*zz*np.exp(lt)*s+(np.exp(lt)*s)**2)/(1+2*zp*np.exp(lp)*s+(np.exp(lp)*s)**2)
pd.DataFrame({'x':zx,'y':np.abs(f)}).to_csv('resp.csv',index=False,float_format='%.6g')
