import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('instrumento_A.csv'); B=pd.read_csv('instrumento_B.csv')
xa,ya=A.x.values,A.lectura.values; xb,yb=B.x.values,B.lectura.values
for m in [0.5,0.75,1,1.25,1.5,2,3]:
    def res(p):
        a,c,b,al,k=p
        y=al*xb**b
        return np.r_[(a*xa**b+c-ya)/0.0129,(y*(1+k*y**m)-yb)/(0.003*yb)]
    r=least_squares(res,[3.37,0.84,0.62,4.2,0.008/9**(m-1)],x_scale='jac')
    print(m,np.round(r.x,5),'chi2 %.2f'%np.sum(r.fun**2), 'chiB %.2f'%np.sum(r.fun[30:]**2))
# B alone with beta free, quad
def resb(p):
    al,b,k=p; y=al*xb**b; return (y*(1+k*y)-yb)/(0.003*yb)
r=least_squares(resb,[4.2,0.62,0.008]); print('B alone quad',r.x, np.sum(r.fun**2))
