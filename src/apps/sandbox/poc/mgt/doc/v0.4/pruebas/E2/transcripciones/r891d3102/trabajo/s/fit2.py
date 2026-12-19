import numpy as np,pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('bajo.csv');a=pd.read_csv('alto.csv');z=pd.read_csv('zona_x.csv',dtype=str)
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];xz=z.x.astype(float).values
E=np.exp
M={
 'x/(1+x/K)^p':(lambda p,x: E(p[0])*x/(1+x/E(p[1]))**p[2],[1,-1,2.5]),
 'x/(1+(x/K)^b)^c':(lambda p,x: E(p[0])*x/(1+(x/E(p[1]))**p[2])**p[3],[1,-1,1,2.5]),
 'x^a/(1+(x/K)^b)^c':(lambda p,x: E(p[0])*x**p[4]/(1+(x/E(p[1]))**p[2])**p[3],[1,-1,1,2.5,1]),
 'MM*Hinh':(lambda p,x: E(p[0])*x/(E(p[1])+x)/(1+(x/E(p[2]))**p[3]),[1.6,-1.4,-0.1,1.6]),
 'MM*MMinh^m':(lambda p,x: E(p[0])*x/(E(p[1])+x)/(1+x/E(p[2]))**p[3],[1,-2,0,1.5]),
 'MM*MMinh(K1,K2)^2 fixed':(lambda p,x: E(p[0])*x/(E(p[1])+x)/(1+x/E(p[2]))**2,[1,-1,0]),
 'MM*Hinh n=2':(lambda p,x: E(p[0])*x/(E(p[1])+x)/(1+(x/E(p[2]))**2),[1,-1,0]),
 'MM*Hinh n=1.5':(lambda p,x: E(p[0])*x/(E(p[1])+x)/(1+(x/E(p[2]))**1.5),[1,-1,0]),
 'x/(1+x/K)^3':(lambda p,x: E(p[0])*x/(1+x/E(p[1]))**3,[1,0]),
 'MM*MMinh*MMinh':(lambda p,x: E(p[0])*x/(E(p[1])+x)/(1+x/E(p[2]))/(1+x/E(p[3])),[1,-1,0,1]),
 'MM*Hinh*x-terms':(lambda p,x: E(p[0])*x/(E(p[1])+x+x**2/E(p[2]))/(1+x/E(p[3])),[1,-1,0,1]),
 'K+x+x2+x3':(lambda p,x: E(p[0])*x/(E(p[1])+x+x**2/E(p[2])+x**3/E(p[3])),[1,-2,0,1]),
 'K+x+x^n':(lambda p,x: E(p[0])*x/(E(p[1])+x+(x/E(p[2]))**p[3]),[1.5,-1.5,-0.1,2.6]),
 'Hill*Hinh':(lambda p,x: E(p[0])*x**p[4]/(E(p[1])**p[4]+x**p[4])/(1+(x/E(p[2]))**p[3]),[1.4,-1.7,0,1.6,1]),
 'MM*exp(-a x^c)?':(lambda p,x: E(p[0])*x/(E(p[1])+x)*E(-(x/E(p[2]))**p[3]),[1,-1,1,0.3]),
}
np.random.seed(0)
out={}
for k,(f,p0) in M.items():
    best=None
    for t in range(60):
        p=np.array(p0,float)+np.random.randn(len(p0))*(0.7 if t else 0)
        try:
            with np.errstate(all='ignore'):
                r=least_squares(lambda p: np.nan_to_num(np.log(np.abs(f(p,x))+1e-300)-np.log(y),nan=1e3),p,method='trf',max_nfev=5000)
        except Exception: continue
        if best is None or r.cost<best.cost: best=r
    rss=2*best.cost;n=len(x);kp=len(p0)
    aicc=n*np.log(rss/n)+2*kp+2*kp*(kp+1)/(n-kp-1)
    pred=f(best.x,xz)
    out[k]=dict(rss=rss,aicc=aicc,p=best.x,pred=pred,k=kp)
    print(f"{k:24s} rms={np.sqrt(rss/n):.4f} chi2={rss/0.015**2:.1f} AICc={aicc:.1f} max={pred.max():.3f} p={np.round(best.x,3)}")
np.save('s/out.npy',out,allow_pickle=True)
