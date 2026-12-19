import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
L=np.r_[A.L,B.L].astype(float);y=np.r_[A.y,B.y]
X=np.arange(30,151,10.);s=0.005
def wlc(p,L):
    s_,P=p; return s_*(2*P*L-2*P**2*(1-np.exp(-L/P)))
def wlc0(p,L):
    s_,P,L0=p; L=L+L0; return s_*(2*P*L-2*P**2*(1-np.exp(-L/P)))
def M1(p,L):
    la,al,lx,k=p; return np.exp(la)*L**al*(1+(L/np.exp(lx))**k)**(-(al-1)/k)
def M2(p,L): # power + linear crossover additive-harmonic
    a,al,b=p; return 1/(1/(a*L**al)+1/(b*L))
def M3(p,L):
    a,al,b,c=p; return 1/(1/(a*L**al)+1/(b*L+c))
def M4(p,L): # exp crossover in exponent
    la,al,xi=p; return np.exp(la)*L**al*np.exp(-(al-1)*0) if False else None
models={'wlc':(wlc,[[1,10],[1,30],[2,20]]),'wlc0':(wlc0,[[1,20,1],[1,30,2]]),
 'M1':(M1,[[0.74,1.75,4.08,1.5],[0.7,1.8,3.5,1],[0.7,1.7,4.5,3]]),'M2':(M2,[[2,1.7,44],[1,2,45]]),'M3':(M3,[[2,1.7,45,-500],[1,1.9,45,-800]])}
out={}
for n,(f,p0s) in models.items():
    best=None
    for p0 in p0s:
        try:
            r=least_squares(lambda p:np.log(f(p,L)/y)/s,p0,max_nfev=20000)
        except Exception as e: print(n,e);continue
        if best is None or r.cost<best.cost: best=r
    p=best.x; pr=f(p,X); out[n]=pr
    rA=np.log(f(p,A.L.values)/A.y)/s; rB=np.log(f(p,B.L.values)/B.y)/s
    print(n,np.round(p,4),'chi2 %.1f A %.1f B %.1f'%(2*best.cost,(rA**2).sum(),(rB**2).sum()))
    print('  ',np.round(pr,0))
