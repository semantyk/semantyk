import numpy as np,pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('bajo.csv');a=pd.read_csv('alto.csv');z=pd.read_csv('zona_x.csv',dtype=str)
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];xz=z.x.astype(float).values
E=np.exp
out=np.load('s/out.npy',allow_pickle=True).item()
M={
 'x/(1+x/K)^p':lambda p,x: E(p[0])*x/(1+x/E(p[1]))**p[2],
 'x/(1+(x/K)^b)^c':lambda p,x: E(p[0])*x/(1+(x/E(p[1]))**p[2])**p[3],
 'x^a/(1+(x/K)^b)^c':lambda p,x: E(p[0])*x**p[4]/(1+(x/E(p[1]))**p[2])**p[3],
 'MM*Hinh':lambda p,x: E(p[0])*x/(E(p[1])+x)/(1+(x/E(p[2]))**p[3]),
 'Hill*Hinh':lambda p,x: E(p[0])*x**p[4]/(E(p[1])**p[4]+x**p[4])/(1+(x/E(p[2]))**p[3]),
 'K+x+x^n':lambda p,x: E(p[0])*x/(E(p[1])+x+(x/E(p[2]))**p[3]),
}
rng=np.random.default_rng(1)
fits={k:f(out[k]['p'],x) for k,f in M.items()}
R={}
for k,f in M.items():
    p0=out[k]['p'];yh=f(p0,x);preds=[]
    for i in range(150):
        yb=yh*np.exp(0.015*rng.standard_normal(len(x)))
        with np.errstate(all='ignore'):
            r=least_squares(lambda p: np.nan_to_num(np.log(np.abs(f(p,x))+1e-300)-np.log(yb),nan=1e3),p0,method='trf',max_nfev=3000)
        preds.append(f(r.x,xz))
    P=np.array(preds);R[k]=P
    print(f"{k:20s} AICc={out[k]['aicc']:.1f}",'mean',np.round(P.mean(0),3)[[0,4,6,8,12,14]],'relsd',np.round(P.std(0)/P.mean(0),3)[[0,4,6,8,12,14]])
np.save('s/boot.npy',R,allow_pickle=True)
