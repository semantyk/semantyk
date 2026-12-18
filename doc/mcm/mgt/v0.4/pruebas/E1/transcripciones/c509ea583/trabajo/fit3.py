import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.special import erf
from scipy.integrate import cumulative_trapezoid
b=pd.read_csv('regimen_bajo.csv'); a=pd.read_csv('regimen_alto.csv'); z=pd.read_csv('zona_x.csv')
d=pd.concat([b,a]); lx=np.log(d.x.values); ly=np.log(d.y.values); lz=np.log(z.x.values)
grid=np.linspace(np.log(1e-3),np.log(200),4001)
def mk(shape):
    def f(p,l):
        c,al,be,l0,w=p; w=np.exp(w)
        s=shape((grid-l0)/w)  # 0..1
        slope=-al+(al-be)*s
        I=cumulative_trapezoid(slope,grid,initial=0)
        return c+np.interp(l,grid,I)
    return f
shapes={'logistic':lambda t:1/(1+np.exp(-t)),'erf':lambda t:0.5*(1+erf(t)),'atan':lambda t:0.5+np.arctan(t)/np.pi,
 'alg':lambda t:0.5*(1+t/np.sqrt(1+t*t))}
preds={}
for nm,sh in shapes.items():
    f=mk(sh); best=None
    for l0 in [-4,-3,-2,-1,0]:
        for w in [-1,0,1]:
            r=least_squares(lambda p:f(p,lx)-ly,[ly[0]+1.7*lx[0]-0,1.7,0.7,l0,w])
            if best is None or r.cost<best.cost: best=r
    preds[nm]=np.exp(f(best.x,lz))
    print(nm,best.x,'rms',np.std(best.fun),'cost',best.cost)
P=pd.DataFrame(preds); P.insert(0,'x',z.x.values)
pd.set_option('display.width',200); print(P)
print((P.iloc[:,1:].max(1)/P.iloc[:,1:].min(1)-1).round(4).values)
A,al,B,be=np.exp(1.92629775),1.62111447,np.exp(2.58218058),0.80249598
zs=z.x.values; ysum=A*zs**-al+B*zs**-be
print('sum vs logistic ratio',(ysum/P.logistic.values).round(3))
out=pd.DataFrame({'x':z.x.values,'y':np.sqrt(P.logistic.values*P.erf.values)})
out.to_csv('respuesta.csv',index=False,float_format='%.6g')
