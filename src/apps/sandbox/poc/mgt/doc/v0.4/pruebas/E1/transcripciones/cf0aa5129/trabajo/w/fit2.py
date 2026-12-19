import pandas as pd, numpy as np
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/cf0aa5129/fuente_A.csv');B=pd.read_csv('/tmp/e1/cf0aa5129/fuente_B.csv')
LA,yA=A.L.values*1.0,A.y.values;LB,yB=B.L.values*1.0,B.y.values
X=np.arange(30,151,10)*1.0
def cross(L,lc,lL0,a,q,b=1.0):
    L0=np.exp(lL0); return np.exp(lc)*L**a*(1+(L/L0)**q)**((b-a)/q)
def fitq(q=None,bfree=False):
  def unpack(p):
    i=0; lc,lL0,a=p[0],p[1],p[2]; i=3
    qq=q if q is not None else p[i]; i+= (q is None)
    b=p[i] if bfree else 1.0; i+=bfree
    lk=p[i]; return (lc,lL0,a,qq,b),lk
  def res(p):
    pp,lk=unpack(p)
    return np.r_[np.log(cross(LA,*pp))-np.log(yA), lk+np.log(cross(LB,*pp))-np.log(yB)]/0.005
  p0=[0,np.log(60),1.8]+([1.5] if q is None else [])+([1.0] if bfree else [])+[0]
  best=None
  for l0 in [3,4,5,6]:
    p0[1]=l0
    try: r=least_squares(res,p0)
    except Exception: continue
    if best is None or r.cost<best.cost: best=r
  pp,lk=unpack(best.x)
  return best.cost*2,pp,np.exp(lk),cross(X,*pp)
for q in [0.5,1,1.5,2,3,5,None]:
  for bf in [False,True]:
    chi,pp,k,pr=fitq(q,bf)
    print(q,bf,'chi2=%.1f'%chi,'L0=%.1f a=%.3f q=%.2f b=%.3f k=%.3f'%(np.exp(pp[1]),pp[2],pp[3],pp[4],k),np.round(pr[[0,3,6,9,12]],0))
