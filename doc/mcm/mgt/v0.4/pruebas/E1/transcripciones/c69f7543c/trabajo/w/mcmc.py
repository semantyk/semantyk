import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); zx=pd.read_csv('zona_x.csv').x.values
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values; z=d.z.values
def H(p,x):
    s=1j*x; return p[0]+p[1]/(1+s*np.exp(p[2]))+p[3]/(1+s*np.exp(p[4]))
def res(p):
    h=H(p,x); return np.r_[(np.log(abs(h))-np.log(y))/0.01,(np.angle(h)-z)/(0.01*abs(z))]
r=least_squares(res,[1.1977,0.5807,-1.9177,-1.1768,-5.4327],x_scale='jac')
p=r.x; C=np.linalg.inv(r.jac.T@r.jac)
L=np.linalg.cholesky(C)
rng=np.random.default_rng(0)
def lp(q): rr=res(q); return -0.5*rr@rr
cur=p.copy(); lc=lp(cur); S=[]; acc=0
for i in range(60000):
    q=cur+0.8*L@rng.normal(size=5); lq=lp(q)
    if np.log(rng.random())<lq-lc: cur,lc=q,lq; acc+=1
    if i>5000 and i%10==0: S.append(cur.copy())
S=np.array(S); print('acc',acc/60000,len(S))
P=np.array([abs(H(s,zx)) for s in S])
mle=abs(H(p,zx))
def wmed(v):
    w=1/v; o=np.argsort(v); cw=np.cumsum(w[o]); return v[o][np.searchsorted(cw,cw[-1]/2)]
opt=np.array([wmed(P[:,j]) for j in range(25)])
for j in range(25): print(f'{zx[j]:9.3f} mle {mle[j]:.4f} mean {P[:,j].mean():.4f} opt {opt[j]:.4f} sd {P[:,j].std():.4f}')
# expected score
er=np.mean(np.abs(opt[None,:]-P)/P); em=np.mean(np.abs(mle[None,:]-P)/P); print('exp err opt',er,'mle',em)
pd.DataFrame({'x':zx,'y':opt}).to_csv('w/pred_d2opt.csv',index=False)
pd.DataFrame({'x':zx,'y':mle}).to_csv('w/pred_d2mle.csv',index=False)
