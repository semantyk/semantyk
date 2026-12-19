import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('instrumento_A.csv'); B=pd.read_csv('instrumento_B.csv'); Z=pd.read_csv('zona_x.csv')
xa,ya=A.x.values,A.lectura.values; xb,yb=B.x.values,B.lectura.values
forms={
 'quad': lambda y,k,m: y+k*y**2,
 'cubic': lambda y,k,m: y+k*y**2+m*y**3,
 'exp': lambda y,k,m: y*np.exp(k*y),
 'hyper': lambda y,k,m: y/(1-k*y),
 'pow': lambda y,k,m: y*(1+abs(k)*y**m) if True else 0,
}
def run(name,sdA):
    F=forms[name]
    def res(p):
        a,c,b,al,k,m=p
        rA=(a*xa**b+c-ya)/sdA
        rB=(F(al*xb**b,k,m)-yb)/(0.003*yb)
        return np.r_[rA,rB]
    p0=[3.37,0.84,0.62,3.5,0.005,0.0 if name!='pow' else 1.0]
    r=least_squares(res,p0,x_scale='jac')
    J=r.jac; dof=len(r.fun)-len(p0); s2=np.sum(r.fun**2)/dof
    try: cov=np.linalg.pinv(J.T@J)*s2
    except: cov=None
    p=r.x
    yz=p[3]*Z.x.values**p[2]
    # gradient for sd
    eps=1e-6; G=[]
    for i in range(6):
        dp=np.zeros(6); dp[i]=eps*max(1,abs(p[i]))
        G.append(((p+dp)[3]*Z.x.values**(p+dp)[2]-yz)/dp[i])
    G=np.array(G).T; sd=np.sqrt(np.einsum('ij,jk,ik->i',G,cov,G))
    chiA=np.sum(r.fun[:30]**2); chiB=np.sum(r.fun[30:]**2)
    print(name,'p=',np.round(p,5),'chi2A %.1f chi2B %.1f'%(chiA,chiB))
    print('  yz',np.round(yz,4)); print('  sd',np.round(sd,4))
    return p,yz,sd
for n in ['quad','cubic','exp','hyper','pow']:
    try: run(n,0.003*3.4)
    except Exception as e: print(n,e)
