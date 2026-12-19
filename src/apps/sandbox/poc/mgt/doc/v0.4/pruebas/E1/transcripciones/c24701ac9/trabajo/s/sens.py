import sys,time; sys.path.insert(0,'s')
from solver import *
from multiprocessing import Pool
mids=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8]
def run(args):
    k,a,b,cv,fam,ufam=args
    p=(b-1)/(b-a)
    comps=make_V(p,a,b,cv,fam)
    Ud=stats.gamma(k,scale=1/k) if ufam=='gamma' else ufam
    return args,[W(Ud,comps,r,0.005) for r in mids]
if __name__=='__main__':
    cases=[(21.2,0.764,2.074,0.06,'lognorm','gamma'),(19,0.764,2.074,0.06,'lognorm','gamma'),(24,0.764,2.074,0.06,'lognorm','gamma'),
           (21.2,0.757,2.074,0.06,'lognorm','gamma'),(21.2,0.764,2.11,0.06,'lognorm','gamma'),(21.2,0.764,2.074,0.07,'lognorm','gamma'),
           (21.2,0.764,2.074,0.06,'gamma','gamma'),(21.2,0.764,2.074,0.06,'norm','gamma')]
    with Pool(4) as pl:
        res=pl.map(run,cases)
    base=np.array(res[0][1])
    print('base',np.round(base,6))
    for a,r in res[1:]:
        print(a,np.round(np.log((np.array(r)+0.001)/(base+0.001)),4))
