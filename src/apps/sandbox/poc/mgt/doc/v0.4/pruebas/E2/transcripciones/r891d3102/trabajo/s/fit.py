import numpy as np,pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('bajo.csv');a=pd.read_csv('alto.csv');z=pd.read_csv('zona_x.csv',dtype=str)
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];xz=z.x.astype(float).values
E=np.exp
models={
 'haldane':(lambda p,x: E(p[0])*x/(E(p[1])+x+x**2/E(p[2])),[1,-2,0]),
 'MM_hillinh':(lambda p,x: E(p[0])*x/(E(p[1])+x)/(1+(x/E(p[2]))**p[3]),[1,-2,0,1.5]),
 'hill_hillinh':(lambda p,x: E(p[0])*x**p[4]/(E(p[1])**p[4]+x**p[4])/(1+(x/E(p[2]))**p[3]),[1,-2,0,1.5,1]),
 'K+x+x^n':(lambda p,x: E(p[0])*x/(E(p[1])+x+(x/E(p[2]))**p[3]),[1,-2,0,2.5]),
 'lin_hillinh':(lambda p,x: E(p[0])*x/(1+(x/E(p[2]))**p[3]),[1,0,0,1.5]),
 'powlaw_inh':(lambda p,x: E(p[0])*x**p[1]/(1+(x/E(p[2]))**p[3]),[1,0.9,0,2.5]),
 'haldane_cubic':(lambda p,x: E(p[0])*x/(E(p[1])+x+x**2/E(p[2])+x**3/E(p[3])),[1,-2,0,1]),
 'MM_exp':(lambda p,x: E(p[0])*x/(E(p[1])+x)*E(-x/E(p[2])),[1,-2,1]),
 'MMxMMinh2':(lambda p,x: E(p[0])*x/(E(p[1])+x)/(1+x/E(p[2]))**p[3],[1,-2,0,1.5]),
}
res={}
for k,(f,p0) in models.items():
    best=None
    for t in range(30):
        p=np.array(p0,float)+np.random.randn(len(p0))*(0.5 if t else 0)
        try:
            r=least_squares(lambda p: np.log(f(p,x))-np.log(y),p,method='lm',max_nfev=20000)
        except Exception as e: continue
        if not np.all(np.isfinite(r.fun)): continue
        if best is None or r.cost<best.cost: best=r
    rss=2*best.cost;n=len(x);kp=len(p0)
    aic=n*np.log(rss/n)+2*kp
    pred=f(best.x,xz)
    res[k]=(rss,aic,best.x,pred)
    print(f"{k:14s} rms={np.sqrt(rss/n):.4f} AIC={aic:.1f} p={np.round(best.x,3)}")
    print('   ',np.round(pred,3))
np.save('s/res.npy',res,allow_pickle=True)
