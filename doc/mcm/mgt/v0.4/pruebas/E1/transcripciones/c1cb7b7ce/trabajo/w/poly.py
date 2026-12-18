import numpy as np,pandas as pd
A=pd.read_csv('/tmp/e1/c1cb7b7ce/fuente_A.csv');B=pd.read_csv('/tmp/e1/c1cb7b7ce/fuente_B.csv')
u=np.log(np.r_[A.L.values,B.L.values].astype(float));v=np.log(np.r_[A.y.values,B.y.values])
Z=np.log(np.arange(30,151,10.))
for d in [3,4,5,6]:
    q=np.polyfit(u,v,d);r=np.polyval(q,u)-v
    print(d,'chi2 %.1f'%np.sum((r/0.005)**2),np.round(np.exp(np.polyval(q,Z)),0))
    dq=np.polyder(q);print('   slopes',np.round(np.polyval(dq,np.log([3,15,30,60,150,400,2000])),3))
