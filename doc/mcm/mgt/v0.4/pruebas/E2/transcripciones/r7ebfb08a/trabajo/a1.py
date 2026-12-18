import pandas as pd, numpy as np
from scipy.optimize import curve_fit
p=pd.read_csv('patrones.csv'); f=pd.read_csv('muestras_campo.csv'); z=pd.read_csv('zona_x.csv')
print('sdN patrones', np.std(p.lectura_N-p.c_patron,ddof=1), np.mean(p.lectura_N-p.c_patron))
# pairs rep sd M
m=p.lectura_M.values.reshape(-1,2); print('rel rep M', np.std(np.diff(m,axis=1)[:,0]/m.mean(1))/np.sqrt(2))
mm=lambda c,A,K: A*c/(c+K)
po,_=curve_fit(mm,p.c_patron,p.lectura_M,p0=[1,60]); print('MM patrones',po)
r=p.lectura_M-mm(p.c_patron,*po); print(r.values/p.lectura_M.values)
def inv(M,A,K): return K*M/(A-M)
f['cM']=inv(f.lectura_M,*po)
f=f.sort_values('lectura_M')
print(f.lectura_M.describe())
for idx in np.array_split(np.arange(len(f)),12):
    q=f.iloc[idx]
    print(round(q.lectura_M.mean(),3), round(q.lectura_N.mean(),1), round(q.cM.mean(),1), round((q.lectura_N-q.cM).std(),1))
