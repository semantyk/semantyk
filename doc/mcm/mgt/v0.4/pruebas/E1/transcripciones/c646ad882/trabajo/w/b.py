import numpy as np, pandas as pd
for fn in ['../fuente_A.csv','../fuente_B.csv']:
  D=pd.read_csv(fn);x=np.log(D.L.values.astype(float));z=np.log(D.y.values)
  xc=x-x.mean()
  for deg in [1,2]:
    X=np.vander(xc,deg+1); c,res,_,_=np.linalg.lstsq(X,z,rcond=None)
    r=z-X@c; s2=r@r/(len(z)-deg-1); cov=s2*np.linalg.inv(X.T@X)
    print(fn,deg,np.round(c,4),np.round(np.sqrt(np.diag(cov)),4),'rms',np.sqrt(s2).round(4))
