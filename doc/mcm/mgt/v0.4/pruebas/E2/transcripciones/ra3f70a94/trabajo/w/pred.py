import sys; sys.path.insert(0,'/tmp/e2/ra3f70a94/w')
from fit import *
zx=pd.read_csv('/tmp/e2/ra3f70a94/zona_x.csv').t.values
fits={(1,1):[5.262,6.789,4.278,0.98],(1,2):[7.314,6.266,4.373,0.971],(1,3):[8.011,6.098,4.395,0.969]}
R0=R0_of(Z)
out={}
for kE in [2,3]:
  for kI in [1,2]:
    r=minimize(lambda p:nll(p,kE,kI,R0,50.),[6,6.5,4.3,0.97],method='Nelder-Mead',options={'maxiter':1500})
    fits[(kE,kI)]=list(r.x); print(kE,kI,round(r.fun,2),np.round(r.x,3),flush=True)
for k,p in fits.items():
    ts,y,inc=sim(p,k[0],k[1],R0)
    out[str(k)]=y[zx]
    print(k,np.round(y[zx]).astype(int),'peak',ts[y.argmax()],round(y.max()),flush=True)
np.save('/tmp/e2/ra3f70a94/w/preds.npy',out,allow_pickle=True)
