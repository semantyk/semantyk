import sys; sys.path.insert(0,'/tmp/e2/ra3f70a94/w')
from fit import *
zx=pd.read_csv('/tmp/e2/ra3f70a94/zona_x.csv').t.values
for kI,p0 in [(1,[5.262,6.789,4.278,0.98]),(2,[7.314,6.266,4.373,0.971])]:
  for zf in [0.99,1.01]:
    R0=R0_of(Z*zf)
    r=minimize(lambda p:nll(p,1,kI,R0,50.),p0,method='Nelder-Mead',options={'maxiter':1500})
    ts,y,inc=sim(r.x,1,kI,R0)
    print(kI,zf,round(r.fun,2),np.round(r.x,3),np.round(y[zx]).astype(int),ts[y.argmax()],flush=True)
