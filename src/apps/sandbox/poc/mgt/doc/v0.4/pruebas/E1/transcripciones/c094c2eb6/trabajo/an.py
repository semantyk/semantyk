import pandas as pd,numpy as np
from scipy.stats import poisson
d=pd.read_csv('pixeles.csv')
ct=pd.crosstab(d.clase_A,d.clase_B).values.astype(float)
S=ct>=100
noise=ct[~S]
print(noise.sum(), noise.mean())
R=ct.sum(1);C=ct.sum(0)
X=np.array([[R[i],C[j]] for i in range(8) for j in range(7) if not S[i,j]]);y=noise
a,b=np.linalg.lstsq(X,y,rcond=None)[0];print(a,b)
for i in range(8):
  for j in range(7):
    if not S[i,j]:
      e=a*R[i]+b*C[j]; p=poisson.sf(ct[i,j]-1,e)
      if p<0.2: print(f'A{i+1}|B{j+1} {ct[i,j]:.0f} exp {e:.1f} p {p:.3f}')
