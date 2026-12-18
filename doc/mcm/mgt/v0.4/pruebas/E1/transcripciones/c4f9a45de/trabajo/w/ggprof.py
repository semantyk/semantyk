import json,numpy as np,sys
from fitgg import *
from scipy import optimize
d=json.load(open('gg1.json'))
phi0=np.array(d['phi0']); r0=np.array(d['r0']); J=np.array(d['J'])
def tot(ph):
    rr=r0+J@(ph-phi0); return nll_samples(ph)+0.5*(((rr-obs)/sig)**2).sum()
base=np.exp(mid_vec(np.array(d['phi'])))-0.001
print('ggMAP',' '.join(f'{x:.5g}' for x in base),flush=True)
for c in [0.8,1.25]:
    lc=np.log(c)
    f=lambda q: tot(np.concatenate([[q[0],lc],q[1:]]))
    q0=np.delete(np.array(d['phi']),1)
    r=optimize.minimize(f,q0,method='Nelder-Mead',options={'maxiter':20000,'xatol':1e-7,'fatol':1e-8})
    ph=np.concatenate([[r.x[0],lc],r.x[1:]])
    rv=regime_vec(ph)
    print(c,'tot',r.fun,'(lin) true resid',np.round((rv-obs)/sig,2),'A',np.exp(r.x[0]),flush=True)
    m=np.exp(mid_vec(ph))-0.001
    print('  ',' '.join(f'{x:.5g}' for x in m),flush=True)
