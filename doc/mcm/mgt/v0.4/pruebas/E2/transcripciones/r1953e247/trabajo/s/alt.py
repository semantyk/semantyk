import pandas as pd,numpy as np
from scipy.optimize import least_squares
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv')
x=np.r_[L.x,R.x];y=np.r_[L.y,R.y]
xz=pd.read_csv('zona_x.csv').x.values
M={
'cross':(lambda p,x: p[0]*x+p[1]*x**2*(1+(abs(p[2])/x)**p[3])**p[4],[0.18,0.33,1,0.3,1]),
'blend':(lambda p,x: p[0]*x+p[1]*x**2+p[2]*x**1.75/(1+(x/abs(p[3]))**p[4]+(abs(p[5])/x)**p[4]),[0.18,0.33,0.3,1e3,1,1e-4]),
'addpow':(lambda p,x: p[0]*x+p[1]*x**2+p[2]*x**p[3],[0.18,0.38,0.5,1.5]),
'mixexp':(lambda p,x: x*(p[0]+p[1]*x)**1 * 1,[0.18,0.38]),
}
for k,(f,p0) in M.items():
  try:
    r=least_squares(lambda p: np.log(np.abs(f(p,x))+1e-300)-np.log(y),p0,max_nfev=50000)
    print(k,np.round(r.x,4),'chi2=%.1f'%np.sum((r.fun/.01)**2)); print('  ',np.round(f(r.x,xz),4))
  except Exception as e: print(k,e)
