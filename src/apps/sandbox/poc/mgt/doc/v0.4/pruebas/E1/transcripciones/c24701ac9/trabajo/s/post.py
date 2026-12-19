import sys,pickle; sys.path.insert(0,'s')
from solver import *
import pandas as pd
from scipy import optimize
u=pd.read_csv('muestra_u.csv').u.values; v=pd.read_csv('muestra_v.csv').v.values
res=pickle.load(open('s/jac.pkl','rb'))
th0=np.array(res[0][0]); d=np.array([1.0,0.004,0.02,0.006])
def vec(r): return np.concatenate([np.log(r[1]),np.log(np.array(r[2])+0.001)])
y0=vec(res[0]); J=np.stack([(vec(res[i+1])-y0)/d[i] for i in range(4)],1)
obs_hi=np.log([1.2484,1.616,2.2719,2.7695])
def samp_ll(th):
    k,a,b,cv=th
    if not(a<1<b) or k<=1 or cv<=0: return -1e18
    p=(b-1)/(b-a); s=np.sqrt(np.log(1+cv**2))
    lu=stats.gamma.logpdf(u,k,scale=1/k).sum()
    pv=p*stats.lognorm.pdf(v,s,scale=a*np.exp(-s*s/2))+(1-p)*stats.lognorm.pdf(v,s,scale=b*np.exp(-s*s/2))
    return lu+np.log(pv).sum()
r=optimize.minimize(lambda t:-samp_ll(t),th0,method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-8,maxiter=5000))
mle=r.x; print('sample MLE',mle,'p',(mle[2]-1)/(mle[2]-mle[1]))
# numerical hessian
eps=np.array([0.2,0.0005,0.003,0.001]); H=np.zeros((4,4))
f=lambda t:-samp_ll(t)
for i in range(4):
  for j in range(4):
    ei=np.eye(4)[i]*eps[i]; ej=np.eye(4)[j]*eps[j]
    H[i,j]=(f(mle+ei+ej)-f(mle+ei-ej)-f(mle-ei+ej)+f(mle-ei-ej))/(4*eps[i]*eps[j])
C=np.linalg.inv(H); print('sd',np.sqrt(np.diag(C)))
def lo_ll(th):
    k,a,b,cv=th; p=(b-1)/(b-a); comps=make_V(p,a,b,cv); Ud=stats.gamma(k,scale=1/k)
    ll=0
    for rho,yo in [(0.11,0),(0.15,2.3172e-07),(0.08,0)]:
        vx,vw=Vgrid(comps,20000); pw=(vw*Ud.cdf(rho*vx)).sum()
        lam=1e7*pw; yp=low_y(Ud,comps,rho)
        if yo==0: ll+=-lam
        else:
            n=yo/(yp/pw)*1e7/1e7*1e7/1e7  # n = yo*1e7 / mcond, mcond=yp/pw
            n=yo*1e7/(yp/pw)
            from scipy.special import gammaln
            ll+=n*np.log(lam)-lam-gammaln(n+1)
    return ll
rng=np.random.default_rng(0)
M=3000
TH=rng.multivariate_normal(mle,C,M)
TH=TH[(TH[:,1]<1)&(TH[:,2]>1)&(TH[:,3]>0)]
for sig in [0.006,0.01]:
    LW=[];P=[]
    for th in TH:
        pr=y0+J@(th-th0)
        ll_hi=-0.5*np.sum(((obs_hi-pr[:4])/sig)**2)
        LW.append(ll_hi); P.append(pr[4:])
    LW=np.array(LW); P=np.array(P)
    # lo likelihood on subset (expensive) -> compute for all
    if sig==0.006:
        LL=np.array([lo_ll(th) for th in TH])
    lw=LW+LL; w=np.exp(lw-lw.max()); w/=w.sum()
    print('sig',sig,'ESS',1/np.sum(w**2))
    print(' post mean th',(w[:,None]*TH).sum(0))
    med=[]
    for j in range(11):
        o=np.argsort(P[:,j]); cw=np.cumsum(w[o]); med.append(P[o,j][np.searchsorted(cw,0.5)])
    med=np.array(med); print(' median y',np.round(np.exp(med)-0.001,6))
    print(' exp abs err',[round(float((w*np.abs(P[:,j]-med[j])).sum()),4) for j in range(11)])
    np.save('s/med_%g.npy'%sig,np.exp(med)-0.001)
    # without lo
    w2=np.exp(LW-LW.max()); w2/=w2.sum(); print(' noLo post th',(w2[:,None]*TH).sum(0))
