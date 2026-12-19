import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.special import erf
from scipy.integrate import cumulative_trapezoid
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
L=np.r_[A.L,B.L].astype(float);y=np.r_[A.y,B.y]
X=np.arange(30,151,10.);s=0.005
grid=np.exp(np.linspace(np.log(3),np.log(2000),4000))
def from_exponent(expo,la,Lq):
    e=expo(grid); ly=cumulative_trapezoid(e,np.log(grid),initial=0)+la
    return np.exp(np.interp(np.log(Lq),np.log(grid),ly))
fams={
 'logistic':lambda p:(lambda g:1+(p[1]-1)/(1+(g/np.exp(p[2]))**p[3])),
 'expo':lambda p:(lambda g:1+(p[1]-1)*np.exp(-(g/np.exp(p[2]))**p[3])),
 'erf':lambda p:(lambda g:1+(p[1]-1)*0.5*(1-erf((np.log(g)-p[2])/p[3]))),
}
for n,F in fams.items():
    best=None
    for p0 in [[2.7,1.75,4,1.5],[2.7,1.8,3.5,1],[2.7,1.7,4.5,3],[2.7,1.8,3,0.5],[2.7,1.75,4,0.7]]:
        try:r=least_squares(lambda p:np.log(from_exponent(F(p),p[0],L)/y)/s,p0,bounds=([-5,1,0,0.05],[10,3,9,20]))
        except Exception as e: continue
        if best is None or r.cost<best.cost: best=r
    p=best.x;print(n,np.round(p,3),'chi2 %.1f'%(2*best.cost),'xi',np.exp(p[2]))
    print('  ',np.round(from_exponent(F(p),p[0],X),0))
# profile k for logistic
F=fams['logistic']
for k in [0.7,1,1.25,1.5,2,3,5]:
    best=None
    for p0 in [[2.7,1.75,4],[2.7,1.8,3.5],[2.7,1.7,4.5]]:
        r=least_squares(lambda q:np.log(from_exponent(F([*q,k]),q[0],L)/y)/s,p0)
        if best is None or r.cost<best.cost: best=r
    q=best.x;print('k',k,'chi2 %.1f'%(2*best.cost),np.round(q,3),np.round(from_exponent(F([*q,k]),q[0],X)[[0,3,6,12]],0))
