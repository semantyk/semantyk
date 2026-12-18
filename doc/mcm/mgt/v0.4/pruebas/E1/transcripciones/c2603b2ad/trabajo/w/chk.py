import numpy as np, pandas as pd
from scipy.optimize import curve_fit
A=pd.read_csv('../regimen_A.csv');B=pd.read_csv('../regimen_B.csv')
xa,ya=A.x.values,A.y.values; xb,yb=B.x.values,B.y.values
for x,y in zip(xb,yb):
  if x<5.0:
    i=np.argmin(abs(xa-x)); print(f"B x={x:.3f} y={y:.3f} | A nearest x={xa[i]:.3f} y={ya[i]:.3f} diff={y-ya[i]:.2f} ({(y-ya[i])/(0.02*np.sqrt(2)):.0f} sigma)")
def fB(x,c,b,t,a,w,p): return c+b*np.exp(-x/t)+a*np.sin(w*x+p)
for w in [2.703]:
  q,_=curve_fit(fB,xb,yb,p0=[2.64,1.9,3.6,0.05,w,0]); print('B+osc',q,np.sqrt(np.mean((fB(xb,*q)-yb)**2)))
# A's local slope in overlap vs B
print('A slope 4.2-4.96', np.polyfit(xa[xa>4.2],ya[xa>4.2],1)[0], 'B slope 4-5.2', np.polyfit(xb[xb<5.2],yb[xb<5.2],1)[0])
