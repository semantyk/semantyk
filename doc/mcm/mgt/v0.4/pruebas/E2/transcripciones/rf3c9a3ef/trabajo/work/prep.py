import pandas as pd, unicodedata, re
from difflib import SequenceMatcher
def norm(s):
    s=str(s) if pd.notna(s) else ''
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z ]','',s).strip()
A=pd.read_csv('registro_A.csv',dtype=str).fillna('')
B=pd.read_csv('registro_B.csv',dtype=str).fillna('')
MUNI={}
fulls=sorted(set(norm(m) for m in A.municipio))
def nmun(m):
    m=norm(m.replace('.','. ')).replace('  ',' ')
    toks=m.split()
    best=None;bs=0
    for f in fulls:
        ft=f.split()
        # abbreviation match
        if len(toks)==len(ft) and all(ft[i].startswith(toks[i]) for i in range(len(ft))): return f
        r=SequenceMatcher(None,m.replace(' ',''),f.replace(' ','')).ratio()
        if r>bs: bs,best=r,f
    return best if bs>0.75 else m
A['mun']=A.municipio.map(nmun); B['mun']=B.municipio.map(nmun)
A['nom']=A.nombre.map(norm);A['pat']=A.ap_paterno.map(norm);A['mat']=A.ap_materno.map(norm)
B['nom']=B.nombre.map(norm)
ap=B.apellidos.map(norm).str.split()
B['pat']=ap.str[0].fillna('');B['mat']=ap.map(lambda x:' '.join(x[1:]))
def bdate(r):
    p=r.nacimiento.split('/')
    if r.lote in ('L2','L3'): m,d,y=p
    else: d,m,y=p
    return f'{y}-{int(m):02d}-{int(d):02d}'
B['fecha']=B.apply(bdate,axis=1); A['fecha']=A.fecha_nac
A.to_pickle('work/A.pkl');B.to_pickle('work/B.pkl')
print(sorted(set(B.mun)-set(fulls)))
