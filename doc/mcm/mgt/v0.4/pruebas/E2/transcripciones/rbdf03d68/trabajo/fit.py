import numpy as np, pandas as pd
from scipy.optimize import least_squares
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv');Z=pd.read_csv('zona_x.csv',dtype=str)
zx=Z.x.astype(float).values
X=np.r_[L.x,R.x];Y=np.r_[L.y,R.y]
M={
'A_consenso':(lambda x,q: q[0]*x+q[1]*x**2,[0.18,0.37]),
'B_x15':(lambda x,q: q[0]*x+q[1]*x**1.5+q[2]*x**2,[0.18,0.2,0.37]),
'C_cross':(lambda x,q: q[0]*x*(1+(x/q[1])**q[2])**(1/q[2]),[0.18,0.5,0.5]),
'D_xp':(lambda x,q: q[0]*x+q[1]*x**q[3]+q[2]*x**2,[0.18,0.2,0.37,1.5]),
'E_cross2':(lambda x,q: q[0]*x*(1+(x/q[1])**q[2])**(q[3]/q[2]),[0.18,0.5,0.5,1.0]),
}
res={}
for k,(f,p0) in M.items():
    r=least_squares(lambda p: np.log(np.abs(f(X,p)))-np.log(Y),p0,max_nfev=20000)
    chi=np.sum((r.fun/0.01)**2)
    J=r.jac; cov=np.linalg.pinv(J.T@J)*1e-4
    pred=f(zx,r.x)
    # delta method
    eps=1e-6;G=[]
    for i in range(len(r.x)):
        dp=np.zeros_like(r.x);dp[i]=eps*max(1,abs(r.x[i]))
        G.append((np.log(f(zx,r.x+dp))-np.log(pred))/dp[i])
    G=np.array(G).T;sd=np.sqrt(np.einsum('ij,jk,ik->i',G,cov,G))
    res[k]=(pred,sd)
    print(k,np.round(r.x,4),'chi2=%.1f n=%d'%(chi,len(r.x)), 'resL',np.round(r.fun[:12]/0.01,1).tolist()[:0])
    print('  pred',np.round(pred,4).tolist())
    print('  relsd',np.round(sd,3).tolist())
np.save('res.npy',res,allow_pickle=True)
