import numpy as np, pandas as pd
c=pd.read_csv('corto.csv'); l=pd.read_csv('largo.csv')
# long: log-linear and quadratic
p=np.polyfit(l.t,np.log(l.y),1); print('long lin',p, 'resid',np.log(l.y)-np.polyval(p,l.t))
p2=np.polyfit(l.t,np.log(l.y),2); print('long quad',p2)
# short: y = a + b sqrt t + c t
A=np.vstack([np.ones(14),np.sqrt(c.t),c.t]).T
s,*_=np.linalg.lstsq(A,c.y,rcond=None); print('short',s, (c.y-A@s)/c.y)
A=np.vstack([np.ones(14),np.sqrt(c.t),c.t,c.t**1.5]).T
s,*_=np.linalg.lstsq(A,c.y,rcond=None); print('short4',s)
