import sys; sys.argv=['x','m12']
exec(open('w/hmm.py').read())
t=np.load('w/th_sin.npy'); tt=np.arange(12); e=t[6]*np.cos(2*np.pi*tt/12)+t[7]*np.sin(2*np.pi*tt/12)
th0=np.r_[t[:6],e[:11],t[8:]]
print(nll(th0))
r=minimize(nll,th0,method='L-BFGS-B',options={'maxiter':500}); print(r.fun,r.nit)
d=unpack(r.x); print(np.round(d['seas'][:12],3), d['sA'],d['sB'],d['sB2'],d['phi'],d['sig'],d['lk'])
np.save('w/th_m12.npy',r.x)
