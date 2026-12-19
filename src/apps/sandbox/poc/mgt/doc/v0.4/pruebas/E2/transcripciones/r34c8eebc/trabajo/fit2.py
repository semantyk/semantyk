import numpy as np, pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('bajo.csv');a=pd.read_csv('alto.csv');z=pd.read_csv('zona_x.csv')
X=np.r_[b.x,a.x];Y=np.r_[b.y,a.y];lY=np.log(Y);zx=z.x.values
L=np.log
mods={
'genhal':(lambda p,x: p[0]+L(x)-L(np.exp(p[1])+x+(x/np.exp(p[2]))**p[3]),[0,-2,0,2]),
'hillinh':(lambda p,x: p[0]+p[3]*L(x)-L(np.exp(p[1]*p[3])+x**p[3])-L(1+(x/np.exp(p[2]))**p[4]),[0,-2,0,1,1.5]),
'mm_inh2':(lambda p,x: p[0]+L(x)-L(np.exp(p[1])+x)-L(1+(x/np.exp(p[2]))**p[3]),[0,-2,0,1.5]),
'genhal_h':(lambda p,x: p[0]+p[4]*L(x)-L(np.exp(p[1])+x**p[4]+(x/np.exp(p[2]))**p[3]),[0,-2,0,2.5,1]),
'sbpl':(lambda p,x: p[0]+p[1]*L(x)-(p[3]/p[4])*L(1+(x/np.exp(p[2]))**p[4]),[0,1,-1,2.5,1]),
'mm_inh_sq':(lambda p,x: p[0]+L(x)-L(np.exp(p[1])+x)-p[3]*L(1+x/np.exp(p[2])),[0,-2,0,1.5]),
'twoproc':(lambda p,x: -L(np.exp(p[0])/x+np.exp(p[1])+np.exp(p[2])*x+np.exp(p[3])*x**2),[-3,-1.7,-1,-2.7]),
'cubden':(lambda p,x: -L(np.exp(p[0])/x+np.exp(p[1])+np.exp(p[2])*x+np.exp(p[3])*x**2+np.exp(p[4])*x**0.5),[-3,-1.7,-1,-2.7,-2]),
}
out={}
for n,(f,p0) in mods.items():
    best=None
    for t in range(30):
        pp=np.array(p0)+np.random.default_rng(t).normal(0,0.5,len(p0))*(t>0)
        try: r=least_squares(lambda p:(f(p,X)-lY)/0.015,pp,max_nfev=20000)
        except Exception: continue
        if np.all(np.isfinite(r.fun)) and (best is None or r.cost<best.cost): best=r
    r=best; chi=2*r.cost; k=len(p0)
    J=r.jac; cov=np.linalg.pinv(J.T@J)
    pr=f(r.x,zx)
    eps=1e-6; G=np.array([(f(r.x+eps*np.eye(k)[i],zx)-pr)/eps for i in range(k)]).T
    se=np.sqrt(np.einsum('ij,jk,ik->i',G,cov,G))
    out[n]=(chi,k,np.exp(pr),se)
    print(f"{n:10s} chi2={chi:6.2f} k={k} AICc={chi+2*k+2*k*(k+1)/(24-k-1):6.2f} peak={np.exp(pr).max():.3f}",np.round(np.exp(pr),3),np.round(se.max(),3),np.round(r.x,3))
import pickle; pickle.dump(out,open('out.pkl','wb'))
