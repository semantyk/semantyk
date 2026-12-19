import numpy as np, pandas as pd
from scipy.optimize import least_squares
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv');Z=pd.read_csv('zona_x.csv',dtype=str)
zx=Z.x.astype(float).values
X=np.r_[L.x,R.x];Y=np.r_[L.y,R.y]
sig=lambda z:1/(1+np.exp(-z))
M={
'D_xp':(lambda x,q: q[0]*x+q[1]*x**q[3]+q[2]*x**2,[0.18,0.2,0.37,1.5]),
'E_cross2':(lambda x,q: q[0]*x*(1+(x/q[1])**q[2])**(q[3]/q[2]),[0.18,0.5,0.5,1.0]),
'F_cross5':(lambda x,q: q[0]*x**q[4]*(1+(x/q[1])**q[2])**(q[3]/q[2]),[0.18,0.5,0.5,1.0,1.0]),
'G_axcxp':(lambda x,q: q[0]*x+q[1]*x**q[2],[0.18,0.4,1.9]),
'H_log':(lambda x,q: q[0]*x+q[1]*x**2/(1+q[2]*np.log1p(x/q[3])),[0.18,0.4,0.1,1.0]),
'I_x15xp':(lambda x,q: q[0]*x+q[1]*x**1.5+q[2]*x**2+q[3]*x**q[4],[0.18,0.1,0.35,0.1,1.2]),
'J_2cross':(lambda x,q: q[0]*x*(1+(x/q[1])**q[2])**(1/q[2]) * (1+(x/q[3])**-0.5*q[4]),[0.18,0.5,0.7,10,0.1]),
}
out={}
for k,(f,p0) in M.items():
    best=None
    for t in range(30):
        pp=np.array(p0)*np.exp(np.random.default_rng(t).normal(0,0.3 if t else 0,len(p0)))
        try:
            r=least_squares(lambda p: np.log(np.abs(f(X,p))+1e-300)-np.log(Y),pp,max_nfev=20000)
        except Exception: continue
        if not np.isfinite(r.cost): continue
        if best is None or r.cost<best.cost: best=r
    r=best;chi=np.sum((r.fun/0.01)**2);pred=f(zx,r.x)
    aic=chi+2*len(r.x)
    out[k]=(pred,chi,len(r.x))
    print(k,np.round(r.x,4),'chi2=%.1f AIC=%.1f'%(chi,aic))
    print('  pred',np.round(pred,4).tolist())
np.save('res2.npy',out,allow_pickle=True)
