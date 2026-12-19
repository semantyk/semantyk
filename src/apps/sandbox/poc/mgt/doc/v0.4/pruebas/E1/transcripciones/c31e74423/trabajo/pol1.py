import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys
from opt2 import *
for f in sys.argv[1:]:
    w=np.load(f); z,s=w[:-1],w[-1]
    z2,s2=run_soft(z.copy(),s,mus=None) if False else run_soft(z.copy(),s)
    print(f,s,'->',s2,energy(z2,s2)[0])
    t=np.mod(z2[2*N:]+np.pi/4,np.pi/2)-np.pi/4
    print(np.round(np.sort(np.degrees(t)),1))
    np.save(f.replace('.npy','_p.npy'),np.concatenate([z2,[s2]]))
