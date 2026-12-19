import pandas as pd, difflib, unicodedata
A=pd.read_csv('/tmp/e2/r2df56a29/registro_A.csv',dtype=str).fillna('')
B=pd.read_csv('/tmp/e2/r2df56a29/registro_B.csv',dtype=str).fillna('')
def bdate(r):
    d=r.nacimiento.split('/')
    if r.lote in('L2','L3'): return f"{d[2]}-{d[0]}-{d[1]}"
    return f"{d[2]}-{d[1]}-{d[0]}"
B['fecha']=B.apply(bdate,axis=1)
# exact date matches: check apellido order per lote
from collections import Counter
c=Counter()
ad={}
for _,a in A.iterrows(): ad.setdefault(a.fecha_nac,[]).append(a)
for _,b in B.iterrows():
    ap=b.apellidos.split()
    for a in ad.get(b.fecha,[]):
        if len(ap)<1: continue
        r=lambda x,y: difflib.SequenceMatcher(None,x.lower(),y.lower()).ratio()
        if len(ap)==2:
            s1=r(ap[0],a.ap_paterno)+r(ap[1],a.ap_materno); s2=r(ap[0],a.ap_materno)+r(ap[1],a.ap_paterno)
            if a.ap_paterno!=a.ap_materno and max(s1,s2)>1.7: c[(b.lote,'normal' if s1>s2 else 'swap')]+=1
print(sorted(c.items()))
print(B.apellidos.str.split().str.len().groupby(B.lote).value_counts())
print((A.ap_materno=='').sum())
