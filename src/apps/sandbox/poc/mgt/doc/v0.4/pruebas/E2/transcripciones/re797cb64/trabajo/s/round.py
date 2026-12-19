import pandas as pd,numpy as np
b=pd.read_csv('/tmp/e2/re797cb64/bajo.csv');a=pd.read_csv('/tmp/e2/re797cb64/alto.csv')
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y]
def chi(m): return np.sum((np.log(m/y)/0.015)**2)
for V,K,Ki,n in [(5,0.25,0.9,1.6),(5,0.243,0.889,1.62),(5,0.25,1,1.5),(5,0.25,0.9,1.5)]:
  print('hillinh',V,K,Ki,n,round(chi(V*x/(K+x)/(1+(x/Ki)**n)),1))
for V,K,n in [(7,0.678,2.785),(7,0.7,2.8),(7,2/3,2.75)]:
  print('mmpow',V,K,n,round(chi(V*x/(K+x)**n),1))
