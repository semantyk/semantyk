import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA=A.L.values.astype(float);yA=A.y.values;LB=B.L.values.astype(float);yB=B.y.values
L=np.r_[LA,LB];y=np.r_[yA,yB]
X=np.arange(30,151,10.);sig=0.005
fams={
'gen':(lambda p,L:np.log(p[0])+p[1]*np.log(L)-(p[1]-1)/p[3]*np.log1p((L/np.exp(p[2]))**p[3]),[2.5,1.7,4,1.5]),
'gen+1/L':(lambda p,L:np.log(p[0])+p[1]*np.log(L)-(p[1]-1)/p[3]*np.log1p((L/np.exp(p[2]))**p[3])+np.log1p(p[4]/L),[2.5,1.7,4,1.5,0]),
'tanh':(lambda p,L:np.log(p[0])+np.log(L)+np.log(np.tanh((L/np.exp(p[2]))**(p[1]-1))),[49,1.7,4,0]),
'tanh^m':(lambda p,L:np.log(p[0])+np.log(L)+np.log(np.tanh((L/np.exp(p[2]))**((p[1]-1)*p[3])))/p[3],[49,1.7,4,1]),
'expcross':(lambda p,L:np.log(p[0])+np.log(L)+(p[1]-1)*np.log(L/np.exp(p[2]))*np.exp(-(L/np.exp(p[2]))**p[3]) ,[49,1.7,4,1]),
'harm+lin':(lambda p,L:-np.log(1/(p[0]*L**p[1])+1/(p[2]*L+p[3])),[2.5,1.7,49,0]),
'quad+lin':(lambda p,L:-0.5*np.log(1/(p[0]*L**p[1])**2+1/(p[2]*L+p[3])**2),[2.5,1.7,49,0]),
}
for nm,(f,p0) in fams.items():
    best=None
    for jit in range(30):
        q=np.array(p0,float)*(1+0.2*np.random.randn(len(p0))) if jit else np.array(p0,float)
        try:
            s=least_squares(lambda p:(f(p,L)-np.log(y))/sig,q,max_nfev=20000)
            if not np.isfinite(s.cost): continue
            if best is None or s.cost<best.cost: best=s
        except Exception: pass
    print(nm,round(2*best.cost,2),np.round(best.x,4),np.round(np.exp(f(best.x,X)),0))
