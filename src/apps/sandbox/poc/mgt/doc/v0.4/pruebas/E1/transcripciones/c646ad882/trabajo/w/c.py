import numpy as np, pandas as pd
A=pd.read_csv('../fuente_A.csv');B=pd.read_csv('../fuente_B.csv')
cA=np.polyfit(np.log(A.L),np.log(A.y),1);cB=np.polyfit(np.log(B.L),np.log(B.y),1)
print(cA,cB)
lx=(cB[1]-cA[1])/(cA[0]-cB[0]);print('L* k=1',np.exp(lx))
for k in [0.5,1/1.4,1,1.4,2,np.e,3,5,10]:
  print(k,np.exp((cB[1]-np.log(k)-cA[1])/(cA[0]-cB[0])))
print('A resid',np.round(np.log(A.y)-np.polyval(cA,np.log(A.L)),4))
print('B resid',np.round(np.log(B.y)-np.polyval(cB,np.log(B.L)),4))
