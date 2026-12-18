import numpy as np,pandas as pd
from scipy.optimize import least_squares
from scipy.special import erf
A=pd.read_csv('/tmp/e1/c4487755c/fuente_A.csv');B=pd.read_csv('/tmp/e1/c4487755c/fuente_B.csv')
La,ya=A.L.values*1.0,A.y.values;Lb,yb=B.L.values*1.0,B.y.values
L=np.r_[La,Lb];y=np.r_[ya,yb]
Lx=np.arange(30,151,10)*1.0
def mk(g):
  def f(p,L):
    la,pp,lb,q=p[:4]
    x=np.exp(la-lb)*L**(pp-q)
    return np.exp(lb)*L**q*g(x,p[4:])
  return f
fams={
 'exp':(mk(lambda x,e:1-np.exp(-x)),[]),
 'tanh':(mk(lambda x,e:np.tanh(x)),[]),
 'erf':(mk(lambda x,e:erf(x*np.sqrt(np.pi)/2)),[]),
 'alg_n':(mk(lambda x,e:x/(1+x**e[0])**(1/e[0])),[1.5]),
 'alg1':(mk(lambda x,e:x/(1+x)),[]),
 'alg2':(mk(lambda x,e:x/np.sqrt(1+x*x)),[]),
 'exp_n':(mk(lambda x,e:(1-np.exp(-x**e[0]))**(1/e[0])),[1.]),
}
for k,(f,ex) in fams.items():
  for fix in (None,'p74q1'):
    def r(p):
      pp=p.copy()
      if fix: pp=np.r_[p[0],1.75,p[1],1.0,p[2:]]
      return np.log(f(pp,L)/y)/0.005
    p0=np.r_[0.78,1.72,3.7,1.0,ex] if not fix else np.r_[0.7,3.8,ex]
    try:
      res=least_squares(r,p0)
      pp=res.x if not fix else np.r_[res.x[0],1.75,res.x[1],1.0,res.x[2:]]
      print('%-6s %-6s chi2=%7.2f'%(k,fix,2*res.cost),np.round(pp,4),np.round(f(pp,Lx)[[0,3,6,9,12]],0))
    except Exception as e: print(k,fix,e)
