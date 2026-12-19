import sys; sys.path.insert(0,'/tmp/e2/r0812cdb0/sc')
from seir import *
R0=R0_from(Z/N); kI,D,kE=2,6.35,2
for L in [5.6,6.0,7.2,7.6]:
    r=minimize(lambda q:nll([np.log(L),q[0],q[1]],R0,kE,D,kI),[np.log(73),-1.6],method='Nelder-Mead',options={'maxiter':200})
    ts,act,nw,cum,S=sim(R0,L,kE,D,kI,np.exp(r.x[0]),r.x[1])
    print(L,round(r.fun,1),ts[np.argmax(act)],round(act.max()));sys.stdout.flush()
