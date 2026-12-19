import numpy as np, pandas as pd
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
la,ya=np.log(LA),np.log(yA)
print('local exp A',np.round(np.diff(ya)/np.diff(la),3))
# fit power + correction
for k in [1,2,3]:
    print(k,np.polyfit(la,ya,k))
lb,yb=np.log(LB),np.log(yB)
print('local exp B (smoothed)',np.polyfit(lb,yb,2))
print('y/L^2 A',yA/LA**2)
print('y/(L ln L) A',yA/(LA*np.log(LA)))
print('y/(L ln L) B',yB/(LB*np.log(LB)))
