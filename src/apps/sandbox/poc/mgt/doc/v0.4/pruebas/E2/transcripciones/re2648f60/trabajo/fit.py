import numpy as np, pandas as pd
from scipy.optimize import least_squares
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv');Z=pd.read_csv('zona_x.csv',dtype=str)
x=np.r_[L.x,R.x];y=np.r_[L.y,R.y]
def m_sum(p,x): a,b=np.exp(p[:2]); return a*x+b*x**2
def m_gen(p,x): a,x0=np.exp(p[:2]);n=p[2]; return a*x*(1+(x/x0)**n)**(1/n)
for name,m,p0 in [('sum',m_sum,[np.log(.19),np.log(.4)]),('gen',m_gen,[np.log(.19),np.log(.5),1.0])]:
    r=least_squares(lambda p: np.log(m(p,x))-np.log(y),p0)
    res=r.fun; print(name,r.x, 'rms',np.sqrt(np.mean(res**2)), 'chi2',np.sum((res/0.01)**2), len(x)-len(p0))
    print(np.round(res*100,2))
