import numpy as np
from scipy.signal import welch
sA=np.load('/tmp/e2/rfed9f43c/s/sA.npy')
f,Pn=welch(np.r_[sA[10500:11850],sA[23000:23650]],nperseg=256)
f,Ps=welch(sA[16000:20000],nperseg=256)
for i in range(0,129,8): print(round(f[i]*8000), Ps[i], Pn[i])
