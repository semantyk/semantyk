import numpy as np, pandas as pd
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
La,ya=A.L.values.astype(float),A.y.values;Lb,yb=B.L.values.astype(float),B.y.values
# local exponents A
for i in range(len(La)-1): print(La[i],np.log(ya[i+1]/ya[i])/np.log(La[i+1]/La[i]))
print('B y/L',yb/Lb)
for i in range(0,len(Lb)-1): print(Lb[i],np.log(yb[i+1]/yb[i])/np.log(Lb[i+1]/Lb[i]))
p=np.polyfit(np.log(La),np.log(ya),1);print('A power',p, np.exp(p[1]))
r=ya/np.exp(np.polyval(p,np.log(La)))-1;print('res',r)
p=np.polyfit(np.log(Lb),np.log(yb),1);print('B power',p,np.exp(p[1]))
r=yb/np.exp(np.polyval(p,np.log(Lb)))-1;print('res',r)
pl=np.polyfit(Lb,yb,1);print('B lin',pl, yb/np.polyval(pl,Lb)-1)
