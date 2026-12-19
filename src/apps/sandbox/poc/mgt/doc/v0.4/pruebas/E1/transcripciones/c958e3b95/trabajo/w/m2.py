exec(open('w/m.py').read().split("r=least_squares")[0])
for name,msk in [('low',p<100),('high',p>100)]:
    def rr(par): return (model(par,p[msk],x[msk])-y[msk])/sig[msk]
    r=least_squares(rr,[6.79e-4,1.214,0,1],x_scale=[1e-5,0.01,0.01,0.01])
    J=r.jac; cov=np.linalg.inv(J.T@J)
    print(name, r.x, np.sqrt(np.diag(cov)), (r.fun**2).mean())
# residual autocorrelation for global fit
par=np.load('w/par.npy')
for pp in np.unique(p):
    m=p==pp; rf=(model(par,p[m],x[m])-y[m])/sig[m]
    print(pp, np.corrcoef(rf[:-1],rf[1:])[0,1].round(3), rf.mean().round(3))
