import numpy as np,pandas as pd
from scipy.optimize import least_squares
from scipy.interpolate import CubicHermiteSpline
b=pd.read_csv('bajo.csv');a=pd.read_csv('alto.csv');z=pd.read_csv('zona_x.csv',dtype=str)
xz=z.x.astype(float).values
# local quadratic fits in log-log at each end
def endfit(d,at):
    lx=np.log(d.x)-np.log(at);ly=np.log(d.y)
    c=np.polyfit(lx,ly,2);return c[2],c[1],c
v0,s0,c0=endfit(b,b.x.iloc[-1]);v1,s1,c1=endfit(a,a.x.iloc[0])
print('low end val,slope,curv',v0,s0,c0[0]*2,'high',v1,s1,c1[0]*2)
for (s0_,s1_) in [(s0,s1)]:
    h=CubicHermiteSpline([np.log(b.x.iloc[-1]),np.log(a.x.iloc[0])],[v0,v1],[s0_,s1_])
    print(np.round(np.exp(h(np.log(xz))),3))
# two-scale flexible
E=np.exp
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y]
f=lambda p,x: E(p[0])*x**p[1]/(1+x/E(p[2]))**p[3]/(1+(x/E(p[4]))**p[5])
best=None;rng=np.random.default_rng(0)
for t in range(200):
    p=np.array([2,1,-1,1,0,1.5])+rng.standard_normal(6)*0.8
    with np.errstate(all='ignore'):
        r=least_squares(lambda p: np.nan_to_num(np.log(np.abs(f(p,x))+1e-300)-np.log(y),nan=1e3),p,method='trf',max_nfev=3000)
    if best is None or r.cost<best.cost: best=r
    if t%40==0: pass
print('2scale chi2',2*best.cost/0.015**2,np.round(best.x,3));print(np.round(f(best.x,xz),3))
# collect many near-optimal solutions of 2scale to see spread
sols=[]
for t in range(300):
    p=np.array([2,1,-1,1,0,1.5])+rng.standard_normal(6)*0.8
    with np.errstate(all='ignore'):
        r=least_squares(lambda p: np.nan_to_num(np.log(np.abs(f(p,x))+1e-300)-np.log(y),nan=1e3),p,method='trf',max_nfev=3000)
    if 2*r.cost/0.015**2<best.cost*2/0.015**2+2: sols.append(f(r.x,xz))
S=np.array(sols);print(len(S),np.round(S.min(0),3),np.round(S.max(0),3))
