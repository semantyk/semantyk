from model2 import *
import sys
mid=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8]
args=list(map(float,sys.argv[1:6]))
c=np.mean([curve(mid,*args,N=10_000_000,seed=s) for s in range(3)],axis=0)
print(args,' '.join(f'{x:.5f}' for x in c),flush=True)
np.save('mid_'+'_'.join(sys.argv[1:4])+'.npy',c)
