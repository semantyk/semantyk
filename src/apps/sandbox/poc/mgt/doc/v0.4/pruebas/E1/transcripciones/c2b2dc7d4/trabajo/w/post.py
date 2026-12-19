import sys; sys.argv=['x','ln','none']
from step import *
S=json.load(open('state_ln.json')); H=S['hist'][-1]
t0=np.array(H['t0']); L0=np.log(H['y0']); J=np.array(H['J'])
nh=len(ZONA); hi=list(HI); obs=np.log([HI[r] for r in hi]); sd=np.array([SD[r] for r in hi])
def mk(wlow=1,whi=1,lowsd=None):
    def tot(t):
        ns=nll_samples(t,VF)
        if not np.isfinite(ns) or ns>1e11: return 1e12
        lin=L0[nh:]+J[nh:]@(t-t0)
        return ns+wlow*nll_reg_low(t)+whi*(((lin-obs)/sd)**2).sum()/2
    return tot
for name,(wl,wh) in {'all':(1,1),'nolow':(0,1),'nohi':(1,0),'samples':(0,0)}.items():
    tot=mk(wl,wh)
    r=optimize.minimize(tot,t0,method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-8,maxfev=4000))
    pred=np.exp(L0+J@(r.x-t0))
    print(name,np.round(r.x,4),'p',round(pfrom(r.x),4)); print('  zona',np.round(pred[:nh],5),' hi',np.round(pred[nh:]/np.exp(obs)-1,4))
    if name=='all':
        # numeric hessian
        x=r.x; n=5; Hs=np.zeros((n,n)); e=np.array([0.3,0.002,0.005,0.002,0.004])
        f0=tot(x)
        for i in range(n):
            for j in range(n):
                ei=np.zeros(n); ej=np.zeros(n); ei[i]=e[i]; ej[j]=e[j]
                Hs[i,j]=(tot(x+ei+ej)-tot(x+ei-ej)-tot(x-ei+ej)+tot(x-ei-ej))/(4*e[i]*e[j])
        C=np.linalg.inv(Hs); print('  se',np.round(np.sqrt(np.diag(C)),4))
        psd=np.sqrt(np.einsum('ij,jk,ik->i',J,C,J)); print('  pred log sd',np.round(psd,4))
        z=np.array(ZONA); yy=pred[:nh]; print('  score-ish sd',np.round(psd[:nh]*yy/(yy+0.001),4),'mean',np.mean(psd[:nh]*yy/(yy+0.001))*0.8)
