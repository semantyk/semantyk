import numpy as np,pandas as pd
from scipy.optimize import least_squares
from scipy.integrate import cumulative_trapezoid
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
L=np.r_[A.L.values,B.L.values].astype(float);y=np.r_[A.y.values,B.y.values]
nA=len(A);Z=np.arange(30,151,10.)
grid=np.exp(np.linspace(np.log(1e-3),np.log(2100),6000))
def integ(dfun,p,Lq):
    d=dfun(grid,p); c=np.r_[0,cumulative_trapezoid(d,grid)]
    return np.interp(Lq,grid,c)
M={}
M['F2']=(lambda L,p: p[0]*L**p[1]*(1+(L/p[2])**p[3])**(-(p[1]-1)/p[3]),[2.5,1.7,50,1.5])
M['F3exp']=(lambda L,p: p[0]*L*np.exp((p[1]-1)*integ(lambda g,pp: np.exp(-(g/pp[2])**pp[3])/g,p,L) - (p[1]-1)*integ(lambda g,pp: np.exp(-(g/pp[2])**pp[3])/g,p,np.array([1.0]))[0]),[2.5,1.7,50,1.0])
def F4(L,p):
    a,pp,c,q=p
    return integ(lambda g,P: P[0]*P[1]*g**(P[1]-1)*(1+(g/P[2])**P[3])**(-(P[1]-1)/P[3]),p,L)
M['F4deriv']=(F4,[2.5,1.7,30,3])
def F5(L,p): # derivative crossover with exp local exponent
    a,pp,c,q=p
    return integ(lambda g,P: P[0]*P[1]*g**(P[1]-1)*np.exp(-(P[1]-1)*0)*1.0*(1+(g/P[2])**P[3])**(-(P[1]-1)/P[3]),p,L)
M['kink']=(lambda L,p: np.where(L<p[2],p[0]*L**p[1],p[0]*p[2]**p[1]+p[0]*p[1]*p[2]**(p[1]-1)*(L-p[2])),[2.5,1.7,32])
M['F2c']=(lambda L,p: p[0]*L**p[1]*(1+(L/p[2])**p[3])**(-(p[1]-1)/p[3])+p[4],[2.5,1.7,50,1.5,0])
M['F2corrA']=(lambda L,p: p[0]*L**p[1]*(1+(L/p[2])**p[3])**(-(p[1]-1)/p[3])*(1+p[4]/L),[2.5,1.7,50,1.5,0])
out={}
for k,(f,p0) in M.items():
    try:
        r=least_squares(lambda p: (np.log(np.abs(f(L,p))+1e-300)-np.log(y))/0.005,p0,max_nfev=5000)
    except Exception as e:
        print(k,'fail',e);continue
    out[k]=f(Z,r.x)
    print(f'{k:9s}',np.round(r.x,3),'chi2 %.1f A %.1f'%(np.sum(r.fun**2),np.sum(r.fun[:nA]**2)))
    print('   ',np.round(out[k],0))
np.save('w/out.npy',out,allow_pickle=True)
