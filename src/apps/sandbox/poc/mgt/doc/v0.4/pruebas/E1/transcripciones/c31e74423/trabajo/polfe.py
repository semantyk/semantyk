import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys
from opt2 import *
f=sys.argv[1]; k=int(sys.argv[2])
K=np.load(f)
for idx in range(k):
    w=K[idx]; z=w[:3*N]; s=w[3*N]
    z2,s2=run_soft(z.copy(),s)
    e=energy(z2,s2)[0]
    t=np.mod(z2[2*N:]+np.pi/4,np.pi/2)-np.pi/4
    print(f,idx,w[-1],'->',s2,e, np.round(np.sort(np.degrees(t)),1),flush=True)
    np.save(f'{f[:-4]}_p{idx}.npy',np.concatenate([z2,[s2]]))
