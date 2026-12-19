import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
k={1:np.exp(0.932),2:np.exp(-0.543)}
sites=[f"S{i:02d}" for i in range(1,31)]
X=np.full((30,24),np.nan)
for i,s in enumerate(sites):
  for t in range(1,25):
    v=[]
    a=A[(A.sitio==s)&(A.mes==t)]
    if len(a) and a.a.notna().iloc[0]: v.append(np.log(a.a.iloc[0]))
    b=B[(B.sitio==s)&(B.mes==t)]
    if len(b) and b.resultado_ug_L.iloc[0]>1.6: v.append(np.log(b.b.iloc[0]/k[1 if t<=12 else 2]))
    if v: X[i,t-1]=np.mean(v)
good=[i for i in range(30) if np.isnan(X[i]).sum()<=4]
print('good',[sites[i] for i in good])
G=X[good]
R=G-np.nanmean(G,axis=1,keepdims=True)
print('month-of-year mean resid', np.round(np.nanmean(R.reshape(len(good),2,12),axis=(0,1)),2))
print('by month', np.round(np.nanmean(R,axis=0),2))
# year diff
print('year2-year1 per site',np.round(np.nanmean(G[:,12:],1)-np.nanmean(G[:,:12],1),2))
# deseason
season=np.nanmean(R.reshape(len(good),2,12),axis=(0,1))
R2=R-np.tile(season,2)
d1=R2[:,1:]-R2[:,:-1]
print('sd resid',np.nanstd(R2),'sd diff1',np.nanstd(d1))
for lag in range(1,7):
  a=R2[:,lag:].ravel(); b=R2[:,:-lag].ravel(); ok=~np.isnan(a)&~np.isnan(b)
  print(lag,np.corrcoef(a[ok],b[ok])[0,1])
np.save('X.npy',X)
