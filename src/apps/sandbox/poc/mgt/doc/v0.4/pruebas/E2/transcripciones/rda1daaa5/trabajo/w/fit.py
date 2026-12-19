import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.integrate import solve_ivp
d1=pd.read_csv('tramo1.csv'); d2=pd.read_csv('tramo2.csv'); zx=pd.read_csv('zona_x.csv')
T=np.r_[d1.t,d2.t]; Y=np.r_[d1.y,d2.y]; LY=np.log(Y)
tz=zx.t.values
def logi(p,t):
    K,r,t0=p; return K/(1+np.exp(-r*(t-t0)))
def res_l(p): return np.log(logi(p,T))-LY
r=least_squares(res_l,[8000,0.1,30]); print('logistic',r.x, np.std(r.fun), 'resid tramo1 mean',r.fun[:18].mean())
# check R2 linear
rl=least_squares(lambda p: logi(p,T)-Y,[8000,0.1,30]); print('logistic linLS',rl.x,1-np.sum(rl.fun**2)/np.sum((Y-Y.mean())**2))
def ode(f,p,y0,tt):
    s=solve_ivp(lambda t,y: f(y,p),(0,tt.max()),[y0],t_eval=np.arange(0,tt.max()+1),rtol=1e-9,atol=1e-6)
    return s.y[0]
models={
 'allee_strong': (lambda y,p: p[0]*y*(y/p[2]-1)*(1-y/p[1]), [0.00001,8200,300]),
 'allee_weak': (lambda y,p: p[0]*y*(1-y/p[1])*(y/(y+p[2])), [0.1,8200,3000]),
 'richards': (lambda y,p: p[0]*y*(1-(y/p[1])**p[2]), [0.03,8200,3]),
 'allee_pow': (lambda y,p: p[0]*y*(1-y/p[1])*(y/p[1])**p[2], [0.1,8200,1]),
}
for name,(f,p0) in models.items():
    def res(q):
        y0=np.exp(q[0]); p=q[1:]
        try:
            yy=ode(f,p,y0,T)
            if len(yy)<T.max()+1 or np.any(yy<=0): return np.ones(len(T))*10
            return np.log(yy[T])-LY
        except Exception: return np.ones(len(T))*10
    best=None
    for scale in [0.3,1,3]:
        q0=np.r_[np.log(980),np.array(p0,float)*np.r_[scale,1,1] if True else p0]
        try:
            rr=least_squares(res,q0,x_scale='jac',max_nfev=3000)
        except Exception as e: continue
        if best is None or rr.cost<best.cost: best=rr
    yy=ode(f,best.x[1:],np.exp(best.x[0]),T)
    sse=np.sum(best.fun**2)
    print(name,best.x, 'sd',np.sqrt(sse/len(T)),'n1',best.fun[:18].std(),'n2',best.fun[18:].std(), 'AIC',len(T)*np.log(sse/len(T))+2*len(best.x))
    print('  pred',np.round(yy[tz]).astype(int))
