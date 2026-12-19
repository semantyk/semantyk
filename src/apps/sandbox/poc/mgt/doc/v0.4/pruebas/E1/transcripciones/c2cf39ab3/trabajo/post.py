import numpy as np, pandas as pd
C=np.load('C_0.npy'); X=np.log(C).mean(0)
yr=(np.arange(24)>=12)
u=X-np.where(yr[None,:],X[:,yr].mean(1,keepdims=True),X[:,~yr].mean(1,keepdims=True))
print(np.round(u.mean(0),3))
print(np.round(u.std(0)/np.sqrt(30),3))
