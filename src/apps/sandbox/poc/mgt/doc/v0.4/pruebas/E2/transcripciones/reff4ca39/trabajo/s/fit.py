import numpy as np, pandas as pd
for n in "AB":
    d=pd.read_csv(f"conjunto_{n}.csv")
    X=np.c_[np.ones(len(d)),np.log(d.x),np.log(d.z)]
    c,res,_,_=np.linalg.lstsq(X,np.log(d.y),rcond=None)
    r=np.log(d.y)-X@c
    print(n,"powerlaw",c,np.std(r))
    # with log^2 terms
    X2=np.c_[X,np.log(d.x)**2,np.log(d.z)**2,np.log(d.x)*np.log(d.z)]
    c2,_,_,_=np.linalg.lstsq(X2,np.log(d.y),rcond=None)
    print(n,"quad",c2,np.std(np.log(d.y)-X2@c2))
