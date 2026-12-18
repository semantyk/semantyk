import numpy as np, pandas as pd
exec(open('fit.py').read().split('res={}')[0])
def slabparts(Bi,tau,t):
    z_=roots('slab',Bi); C=4*np.sin(z_)/(2*z_+np.sin(2*z_)); E=np.exp(-np.outer(t,z_**2)/tau)
    return (E*(C*np.cos(z_))).sum(1),(E*C).sum(1)
def cylparts(Bi,tau,t):
    z_=roots('cyl',Bi); C=2*j1(z_)/(z_*(j0(z_)**2+j1(z_)**2)); E=np.exp(-np.outer(t,z_**2)/tau)
    return (E*C*j0(z_)).sum(1),(E*C).sum(1)
models={
 'bar_midface': lambda Bi,tau,t: np.prod(slabparts(Bi,tau,t),axis=0),
 'cube_midface': lambda Bi,tau,t: (lambda s,c: s*c*c)(*slabparts(Bi,tau,t)),
 'fincyl_side_mid_H=R': lambda Bi,tau,t: cylparts(Bi,tau,t)[0]*slabparts(Bi,tau,t)[1],
}
for name,f in models.items():
    def r(p): return (p[0]*f(np.exp(p[1]),np.exp(p[2]),T)-Y)/Y/0.003
    best=None
    for lBi in np.log([1,3,10]):
        for ltau in [6,7,8]:
            try: s=least_squares(r,[66,lBi,ltau],x_scale=[10,1,1])
            except Exception as e: continue
            if best is None or s.cost<best.cost: best=s
    print(name,best.x,np.exp(best.x[1:]),'chi2',2*best.cost)
