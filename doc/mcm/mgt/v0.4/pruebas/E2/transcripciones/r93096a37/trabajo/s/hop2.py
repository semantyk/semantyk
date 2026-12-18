import sys,json,glob,numpy as np
sys.path.insert(0,'/tmp/e2/r93096a37/s')
from opt import *
seed=int(sys.argv[1]); T=float(sys.argv[2])
rng=np.random.default_rng(seed)
fs=glob.glob('/tmp/e2/r93096a37/s/best_*.json')+glob.glob('/tmp/e2/r93096a37/s/hop_*.json')
bestd=max((json.load(open(f)) for f in fs),key=lambda d:d['v']) if len(sys.argv)<4 else json.load(open(sys.argv[3]))
nm=int(sys.argv[4]) if len(sys.argv)>4 else 1
X=np.array(bestd['puntos']); bv=bestd['v']
import time; t0=time.time()
while time.time()-t0<T:
    Y=X.copy(); k=rng.integers(3)
    if k==0: Y=project(Y+rng.normal(0,0.15*bv,Y.shape))
    elif k==1:
        D=np.linalg.norm(Y[:,None]-Y[None],axis=2);D[np.diag_indices(N)]=9
        i=rng.choice(N,nm,replace=False); Y[i]=randin(nm,rng); Y=project(Y+rng.normal(0,0.05*bv,Y.shape))
    else:
        Y=project(Y+rng.normal(0,0.4*bv,Y.shape))
    Y=relax(Y,rng,iters=150) if k!=0 else Y
    Z=polish(Y)
    ok=(sdist(Z)>=-1e-10).all(); v=mind(Z) if ok else 0
    if v>bv+1e-7:
        bv=v;X=Z;json.dump({'puntos':X.tolist(),'v':bv},open(f'/tmp/e2/r93096a37/s/hop2_{seed}.json','w'));print('imp',k,bv,flush=True)
print('END',bv)
