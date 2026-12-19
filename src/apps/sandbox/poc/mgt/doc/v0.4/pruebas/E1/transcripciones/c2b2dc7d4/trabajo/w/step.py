from core import *
import multiprocessing as mp, json, sys, time, os
from scipy import optimize
VF=sys.argv[1]; MODE=sys.argv[2]
LOADS=ZONA+list(HI)
def job(a):
    t,r=a; return ywait(t,r,vfam=VF,h=0.008 if r>=0.9 else 0.004)
def nll_reg_low(t):
    P15,Y15=low(t,0.15,VF); P11,Y11=low(t,0.11,VF); P08,_=low(t,0.08,VF)
    lam=1e7*P15; s2=2.0/max(lam,1e-3)
    return (np.log(2.3172e-7)-np.log(Y15))**2/(2*s2)+0.5*np.log(s2)+1e7*P11+1e7*P08
dl=np.array([1.0,0.002,0.01,0.002,0.004])
st='state_%s.json'%VF
if __name__=='__main__':
    S=json.load(open(st)) if os.path.exists(st) else {}
    if MODE=='init':
        t0=[21.18,0.76390,2.07184,0.05886,0.06044]
        if VF!='ln':
            t0=list(optimize.minimize(lambda t:nll_samples(t,VF),t0,method='Nelder-Mead',options=dict(xatol=1e-8,fatol=1e-10,maxiter=5000)).x)
        S={'t0':t0,'evals':{}}
    elif MODE.startswith('eval'):
        i=int(MODE[4:]); t=np.array(S['t0'])
        if i>0: t[i-1]+=dl[i-1]
        pool=mp.Pool(4); s=time.time()
        y=pool.map(job,[(tuple(t),r) for r in LOADS]); S['evals'][str(i)]=y
        print('eval',i,time.time()-s)
    elif MODE=='fit':
        t0=np.array(S['t0']); L0=np.log(S['evals']['0'])
        J=np.array([(np.log(S['evals'][str(i+1)])-L0)/dl[i] for i in range(5)]).T
        nh=len(ZONA); hi=list(HI)
        obs=np.log([HI[r] for r in hi]); sd=np.array([SD[r] for r in hi])
        def tot(t):
            ns=nll_samples(t,VF)
            if not np.isfinite(ns) or ns>1e11: return 1e12
            lin=L0[nh:]+J[nh:]@(t-t0)
            val=ns+nll_reg_low(t)+(((lin-obs)/sd)**2).sum()/2
            return val if np.isfinite(val) else 1e12
        r=optimize.minimize(tot,t0,method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-8,maxfev=4000))
        t1=r.x; pred=L0+J@(t1-t0)
        print('t0',t0,'\nt1',t1,'p',pfrom(t1),'obj',r.fun,'samp',nll_samples(t1,VF),'low',nll_reg_low(t1),'samp0',nll_samples(t0,VF))
        print('hi resid t0',np.round(L0[nh:]-obs,4),'pred t1',np.round(pred[nh:]-obs,4))
        print('y0',np.round(np.exp(L0),6)); print('ypred',np.round(np.exp(pred),6))
        print('low t1',low(t1,0.15,VF))
        S.setdefault('hist',[]).append({'t0':list(t0),'t1':list(t1),'y0':list(np.exp(L0)),'pred':list(np.exp(pred)),'J':J.tolist()})
        S['t0']=list(t1); S['evals']={}
    json.dump(S,open(st,'w'))
