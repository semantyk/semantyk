import numpy as np,time
from sep import *
rng=np.random.default_rng(1)
w=np.load('start.npy'); z=w[:-1].copy(); s=w[-1]
z[:2*N]+=rng.normal(0,0.05,2*N); z[2*N:]+=rng.normal(0,0.05,N)
v=init_sep(z)
t0=time.time()
for _ in range(1000): energy(v,s)
print('ms',time.time()-t0)
t0=time.time()
r=minimize(lambda q: (lambda E,g,gs:(10*E+0,10*g))(*energy(q,s+0.05)), v, jac=True, method='L-BFGS-B', options={'maxiter':20000,'ftol':1e-20,'gtol':1e-12})
print(r.nit, r.nfev, r.fun, r.message, time.time()-t0)
