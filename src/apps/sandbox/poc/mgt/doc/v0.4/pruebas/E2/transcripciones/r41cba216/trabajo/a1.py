import pandas as pd,numpy as np
from scipy.signal import savgol_filter
a=pd.read_csv('experimento1.csv');b=pd.read_csv('experimento2.csv')
t=a.t.values;dt=0.05
x=a.x.values
xs=savgol_filter(x,21,4);v1=savgol_filter(x,21,4,deriv=1,delta=dt);a1=savgol_filter(x,21,4,deriv=2,delta=dt)
print('noise x',np.std(x-xs))
v=b.v.values
vs=savgol_filter(v,21,4);a2=savgol_filter(v,21,4,deriv=1,delta=dt)
print('noise v',np.std(v-vs))
from scipy.integrate import cumulative_trapezoid
X2=cumulative_trapezoid(vs,t,initial=0)
print('X2 range',X2.min(),X2.max())
# zero crossings for period
def zc(y):
    s=np.where(np.diff(np.sign(y))>0)[0]; return t[s]
print('x up crossings (of mean)',zc(xs-xs.mean()))
print('v up crossings',zc(vs))
print('exp1 v range',v1.min(),v1.max())
np.savez('/tmp/e2/r41cba216/d.npz',t=t,xs=xs,v1=v1,a1=a1,vs=vs,a2=a2,X2=X2)
