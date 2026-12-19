from core import *
import multiprocessing as mp, json, sys
from scipy import optimize
VF=sys.argv[1] if len(sys.argv)>1 else 'ln'
LOADS=ZONA+list(HI)
def job(a):
    t,r=a; return ywait(t,r,vfam=VF,h=0.008 if r>=0.9 else 0.004)
def evalall(pool,t):
    return np.array(pool.map(job,[(tuple(t),r) for r in LOADS]))
def nll_reg_low(t):
    P15,Y15=low(t,0.15,VF); P11,Y11=low(t,0.11,VF); P08,_=low(t,0.08,VF)
    lam=1e7*P15; s2=2.0/max(lam,1e-3)
    a=(np.log(2.3172e-7)-np.log(Y15))**2/(2*s2)+0.5*np.log(s2)
    a+=1e7*P11+1e7*P08   # -log P(no waiters)
    return a
if __name__=='__main__':
    t0=np.array([21.18,0.76390,2.07184,0.05886,0.06044])
    if VF!='ln':
        r=optimize.minimize(lambda t:nll_samples(t,VF),t0,method='Nelder-Mead',options=dict(xatol=1e-8,fatol=1e-10,maxiter=5000)); t0=r.x
    dl=np.array([1.0,0.002,0.01,0.002,0.004])
    pool=mp.Pool(4)
    for itn in range(3):
        y0=evalall(pool,t0); L0=np.log(y0)
        J=np.zeros((len(LOADS),5))
        for i in range(5):
            t=t0.copy(); t[i]+=dl[i]; J[:,i]=(np.log(evalall(pool,t))-L0)/dl[i]
        nh=len(ZONA); hi=list(HI)
        obs=np.log([HI[r] for r in hi]); sd=np.array([SD[r] for r in hi])
        def tot(t):
            lin=L0[nh:]+J[nh:]@(t-t0)
            return nll_samples(t,VF)+nll_reg_low(t)+(((lin-obs)/sd)**2).sum()/2
        r=optimize.minimize(tot,t0,method='Nelder-Mead',options=dict(xatol=1e-8,fatol=1e-10,maxiter=20000))
        t1=r.x
        pred=L0+J@(t1-t0)
        print('iter',itn,'t0',t0,'-> t1',t1,'p',pfrom(t1),'obj',r.fun, 'samp',nll_samples(t1,VF),'low',nll_reg_low(t1),flush=True)
        print(' base y0', dict(zip(LOADS,np.round(y0,6))))
        print(' hi resid at t0',np.round(L0[nh:]-obs,4),' pred',np.round(pred[nh:]-obs,4))
        print(' low',low(t1,0.15,VF),flush=True)
        t0=t1
    y=evalall(pool,t0)
    print('FINAL',VF,list(t0),pfrom(t0)); print(json.dumps(dict(zip(map(str,LOADS),list(y)))))
    np.save('J_%s.npy'%VF,J); np.save('t_%s.npy'%VF,t0)
