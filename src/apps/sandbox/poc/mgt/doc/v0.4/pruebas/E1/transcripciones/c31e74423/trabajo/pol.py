import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, glob
from opt2 import *
out=[]
for f in sys.argv[1:]:
    K=np.load(f)
    for w in K:
        z,s=w[:-1],w[-1]
        z,s=run_soft(z,s)
        E=energy(z,s)[0]
        out.append(np.concatenate([z,[s]]))
        print(f,round(w[-1],4),'->',s,E,flush=True)
np.save('polished_%d.npy'%os.getpid(),np.array(out))
