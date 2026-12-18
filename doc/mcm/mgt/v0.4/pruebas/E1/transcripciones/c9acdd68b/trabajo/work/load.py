import pandas as pd, unicodedata, json, collections
D='/tmp/e1/c9acdd68b/'
def norm(s):
    s=unicodedata.normalize('NFKD',str(s)); s=''.join(c for c in s if not unicodedata.combining(c)); return ' '.join(s.upper().split())
pA=pd.read_csv(D+'sistema_A/productos.csv',dtype=str,keep_default_na=False)
mA=pd.read_csv(D+'sistema_A/movimientos.csv',dtype=str,keep_default_na=False)
cat=pd.read_csv(D+'sistema_B/catalogo.csv',dtype=str,keep_default_na=False)
cats=pd.read_csv(D+'sistema_B/categorias.csv',dtype=str,keep_default_na=False)
per=pd.read_csv(D+'sistema_B/personal.csv',dtype=str,keep_default_na=False)
alm=pd.read_csv(D+'sistema_B/almacenes.csv',dtype=str,keep_default_na=False)
res=pd.read_csv(D+'sistema_B/resumen_mensual.csv',dtype=str,keep_default_na=False)
catname={norm(r.nombre_cat):r.cod_cat for r in cats.itertuples()}
# product matching
match={}
for a in pA.itertuples():
    cands=[]
    for b in cat.itertuples():
        if norm(a.descripcion)!=norm(b.nombre): continue
        score=0
        if a.peso_kg and b.peso_g: 
            if round(float(a.peso_kg)*1000)==int(b.peso_g): score+=2
            else: score-=5
        if catname.get(norm(a.categoria))==b.cod_cat: score+=1
        else: score-=1
        cands.append((score,b.id_producto))
    print(a.codigo,a.descripcion,a.categoria,a.peso_kg,cands)
A2B={}
for a in pA.itertuples():
    best=None
    for b in cat.itertuples():
        if norm(a.descripcion)!=norm(b.nombre): continue
        ok = not(a.peso_kg and b.peso_g) or round(float(a.peso_kg)*1000)==int(b.peso_g)
        if ok: best=b.id_producto
    if best: A2B[a.codigo]=best
B2A={v:k for k,v in A2B.items()}
almname={norm(r.nombre).replace('ALM-',''):r.id_almacen for r in alm.itertuples()}
def almid(s):
    if not s: return None
    return almname[norm(s).replace('ALMACEN ','')]
mA['alm']=mA.almacen.map(almid)
mA['per']=mA.fecha.str[:4]+mA.fecha.str[5:7]
mA['pid']=mA.codigo_producto.map(lambda c:A2B.get(c))
