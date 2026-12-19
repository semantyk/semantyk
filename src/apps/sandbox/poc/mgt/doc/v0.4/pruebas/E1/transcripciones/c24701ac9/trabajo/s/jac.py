import sys,time,pickle; sys.path.insert(0,'s')
from solver import *
from multiprocessing import Pool
mids=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8]
his=[0.9,0.92,0.94,0.95]; los=[0.05,0.08,0.11,0.15]
def run(th):
    k,a,b,cv=th
    p=(b-1)/(b-a); comps=make_V(p,a,b,cv); Ud=stats.gamma(k,scale=1/k)
    return th,[W(Ud,comps,r,0.01) for r in his],[W(Ud,comps,r,0.005) for r in mids],[low_y(Ud,comps,r) for r in los]
if __name__=='__main__':
    th0=np.array([21.2,0.764,2.074,0.06]); d=np.array([1.0,0.004,0.02,0.006])
    ths=[tuple(th0)]+[tuple(th0+np.eye(4)[i]*d[i]) for i in range(4)]
    with Pool(4) as pl: res=pl.map(run,ths)
    pickle.dump(res,open('s/jac.pkl','wb'))
    for r in res: print(r[0],np.round(r[1],4),np.round(r[2],5),r[3])
