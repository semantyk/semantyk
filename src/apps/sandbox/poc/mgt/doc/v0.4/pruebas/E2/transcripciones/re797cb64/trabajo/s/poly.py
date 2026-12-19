import pandas as pd,numpy as np
b=pd.read_csv('/tmp/e2/re797cb64/bajo.csv');a=pd.read_csv('/tmp/e2/re797cb64/alto.csv')
zx=pd.read_csv('/tmp/e2/re797cb64/zona_x.csv').x.values
x=np.r_[b.x,a.x];ly=np.log(np.r_[b.y,a.y]);u=np.log(x);uz=np.log(zx)
for d in range(2,8):
  c=np.polyfit(u,ly,d);chi2=np.sum(((np.polyval(c,u)-ly)/0.015)**2)
  print(d,round(chi2,2),round(chi2+2*(d+1),2),np.round(np.exp(np.polyval(c,uz)),3))
