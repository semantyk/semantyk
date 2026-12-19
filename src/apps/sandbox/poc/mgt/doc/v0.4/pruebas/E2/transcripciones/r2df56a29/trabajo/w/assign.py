import pandas as pd, numpy as np, sys
from scipy.optimize import linear_sum_assignment
df=pd.read_pickle('/tmp/e2/r2df56a29/w/pairs7.pkl')
A=pd.read_csv('/tmp/e2/r2df56a29/registro_A.csv',dtype=str).fillna('')
B=pd.read_csv('/tmp/e2/r2df56a29/registro_B.csv',dtype=str).fillna('')
print(np.histogram(df.tot,bins=range(-11,15))[0])
thr=float(sys.argv[1])
d=df[df.tot>=thr]
ii=sorted(set(d.i)); jj=sorted(set(d.j))
im={x:k for k,x in enumerate(ii)}; jm={x:k for k,x in enumerate(jj)}
M=np.full((len(ii),len(jj)),-1000.0)
for r in d.itertuples(): M[im[r.i],jm[r.j]]=r.tot
r,c=linear_sum_assignment(-M)
out=[(ii[a],jj[b],M[a,b]) for a,b in zip(r,c) if M[a,b]>-1000]
print(len(out))
pd.DataFrame({'id_a':[A.id_a[a] for a,b,s in out],'id_b':[B.id_b[b] for a,b,s in out]}).to_csv(sys.argv[2],index=False)
# show borderline
d2=df[(df.tot>=thr-3)&(df.tot<thr+3)].sort_values('tot')
for r in d2.itertuples():
    a=A.iloc[r.i];b=B.iloc[r.j]
    print(round(r.tot,1),r.ds,r.sp,r.sm,round(r.sn,1),r.mu,round(r.fw,1),'|',a.nombre,"/",a.ap_paterno,a.ap_materno,a.fecha_nac,a.municipio,'|',b.lote,b.nombre,"/",b.apellidos,b.nacimiento,b.municipio)
