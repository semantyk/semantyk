import pandas as pd, unicodedata, json, collections
D='/tmp/e1/cca1b1811/'
def n(s): return ''.join(c for c in unicodedata.normalize('NFD',str(s)) if unicodedata.category(c)!='Mn').upper().strip()
pa=pd.read_csv(D+'sistema_A/productos.csv',dtype=str,keep_default_na=False)
ma=pd.read_csv(D+'sistema_A/movimientos.csv',dtype=str,keep_default_na=False)
cb=pd.read_csv(D+'sistema_B/catalogo.csv',dtype=str,keep_default_na=False)
cat=pd.read_csv(D+'sistema_B/categorias.csv',dtype=str)
per=pd.read_csv(D+'sistema_B/personal.csv',dtype=str)
alm=pd.read_csv(D+'sistema_B/almacenes.csv',dtype=str)
rb=pd.read_csv(D+'sistema_B/resumen_mensual.csv',dtype=str)
catname={r.cod_cat:r.nombre_cat for r in cat.itertuples()}
# product matching by name+category, weight check
A2B={}
for a in pa.itertuples():
    c=[b for b in cb.itertuples() if n(b.nombre)==n(a.descripcion) and catname[b.cod_cat]==n(a.categoria)]
    if len(c)>1: print('ambig',a.codigo,c)
    if c:
        b=c[0]; A2B[a.codigo]=b.id_producto
        if a.peso_kg and b.peso_g and abs(float(a.peso_kg)*1000-float(b.peso_g))>0.5: print('wdiff',a.codigo,b)
    else: print('Aonly',a.codigo,a.descripcion,a.categoria)
B2A={v:k for k,v in A2B.items()}
print(len(A2B),len(set(A2B.values())))
print('Bonly',[b for b in cb.id_producto if b not in B2A])
# names near-miss
for b in cb.itertuples():
    if b.id_producto not in B2A: print(b)
almmap={n(r.nombre).replace('ALM-',''):r.id_almacen for r in alm.itertuples()}
ma['alm']=ma.almacen.map(lambda s: almmap.get(n(s).replace('ALMACEN ','')) if s else None)
ma['per']=ma.fecha.str[:7].str.replace('-','')
print(ma[ma.alm.isna()])
# compare cells
rb['units']=rb.total_unidades.astype(int); rb['nm']=rb.num_movimientos.astype(int)
ma['u']=ma.unidades.astype(int)
ma['pid']=ma.codigo_producto.map(A2B)
A2B['SKU-0727']='8736'; A2B['SKU-0864']='7931'
B2A={v:k for k,v in A2B.items()}
ma['pid']=ma.codigo_producto.map(A2B)
# fill missing almacen
for i,r in ma[ma.alm.isna()].iterrows():
    cand=rb[(rb.id_producto==r.pid)&(rb.periodo==r.per)]
    known=ma[(ma.pid==r.pid)&(ma.per==r.per)&ma.alm.notna()].groupby('alm').u.sum().to_dict()
    print(r.folio, cand[['id_almacen','nm','units']].values.tolist(), known)
fill={'F57746':'16','F31821':'63','F10660':'61','F85997':'27'}
ma.loc[ma.folio.isin(fill),'alm']=ma.folio.map(fill)
# compare cells for matched products
ga=ma[ma.pid.notna()].groupby(['pid','alm','per']).agg(n=('u','size'),u=('u','sum')).reset_index()
key=lambda d: {(r.pid if hasattr(r,'pid') else r.id_producto, r.alm if hasattr(r,'alm') else r.id_almacen, r.per if hasattr(r,'per') else r.periodo):r for r in d.itertuples()}
KA={(r.pid,r.alm,r.per):(r.n,r.u) for r in ga.itertuples()}
KB={(r.id_producto,r.id_almacen,r.periodo):(r.nm,r.units) for r in rb.itertuples()}
for k in sorted(set(KA)|set(KB)):
    if k[0] in B2A and KA.get(k)!=KB.get(k): print('diff',k,B2A[k[0]],KA.get(k),KB.get(k))
print('folios unique',ma.folio.is_unique, len(ma))
name2cod={v:k for k,v in catname.items()}
P={}  # key -> dict
for a in pa.itertuples():
    k=A2B.get(a.codigo,'A:'+a.codigo)
    P[k]=dict(codigo=a.codigo,cod=name2cod[n(a.categoria)],w=float(a.peso_kg)*1000 if a.peso_kg else None,techs=[t.strip() for t in a.tecnicos.split(';') if t.strip()],inA=True)
for b in cb.itertuples():
    k=b.id_producto
    if k in P:
        assert P[k]['cod']==b.cod_cat
        if P[k]['w'] is None and b.peso_g: P[k]['w']=float(b.peso_g)
    else:
        P[k]=dict(codigo=None,cod=b.cod_cat,w=float(b.peso_g) if b.peso_g else None,techs=[],inA=False)
print('nullw',[k for k,v in P.items() if v['w'] is None])
# persons
pn={}
for r in per.itertuples():
    ap,nm=r.nombre_completo.split(',')
    pn[n(nm.strip()+' '+ap.strip())]=int(r.id_persona)
for v in P.values():
    v['pids']=[pn[n(t)] for t in v['techs']]
city={int(r.id_persona):r.ciudad for r in per.itertuples()}
A={r.id_almacen:dict(reg=r.region,cap=int(r.capacidad),resp=int(r.id_responsable)) for r in alm.itertuples()}
M=[]
for r in ma.itertuples():
    M.append(dict(p=A2B.get(r.codigo_producto,'A:'+r.codigo_producto),a=r.alm,per=r.per,n=1,u=r.u))
for r in rb.itertuples():
    if r.id_producto not in B2A: M.append(dict(p=r.id_producto,a=r.id_almacen,per=r.periodo,n=r.nm,u=r.units))
M=pd.DataFrame(M)
Q={}
Q['Q1']=len(P); Q['Q2']=len(A2B)
Q['Q3']=sorted(int(k) for k,v in P.items() if not v['inA'])
Q['Q4']=sorted(a for a in pa.codigo if a not in A2B)
Q['Q5']=sum(v['w'] for v in P.values() if v['cod']=='C63' and v['w'])/1000
M['reg']=M.a.map(lambda x:A[x]['reg']); M['resp']=M.a.map(lambda x:A[x]['resp']); M['cap']=M.a.map(lambda x:A[x]['cap'])
Q['Q6']=int(M[(M.per=='203106')&(M.reg=='Oriente')].u.sum())
t=M.groupby('a').u.sum().sort_values(); print(t.tail(3)); Q['Q7']=A[t.index[-1]]['resp']
r68=A['68']['resp']; Q['Q8']=sorted(v['codigo'] for v in P.values() if r68 in v['pids'])
resps={x['resp'] for x in A.values()}; techall={p for v in P.values() for p in v['pids']}
Q['Q9']=len(resps&techall)
Q['Q10']=sorted({p for v in P.values() if v['cod']=='C63' for p in v['pids'] if city[p]=='Valle Garza'})
ws=[v['w'] for v in P.values() if 72 in v['pids']]; print('q11',ws); Q['Q11']=sum(ws)/len(ws)
Q['Q12']=int(M[M.resp.map(city)=='Monte Tejón'].u.sum())
t=M[(M.reg=='Norte')&M.p.map(lambda k:P[k]['inA'])].groupby('p').u.sum().sort_values(); print(t.tail(3)); Q['Q13']=P[t.index[-1]]['codigo']
c=0
for k,v in P.items():
    if not v['inA']: continue
    ra={A[a]['resp'] for a in M[M.p==k].a}
    c+=len(set(v['pids'])&ra)
Q['Q14']=c
ks={k for k,v in P.items() if 26 in v['pids']}; Q['Q15']=sorted({int(a) for a in M[M.p.isin(ks)].a})
ws=[(v['codigo'],v['w']) for v in P.values() if v['inA'] and not v['pids']]; print('q16',ws); Q['Q16']=sum(w for _,w in ws)
t=M[M.reg=='Poniente'].groupby('per').u.sum().sort_values(); print(t); p=t.index[-1]; Q['Q17']=p[:4]+'-'+p[4:]
Q['Q18']=int(M[(M.p.map(lambda k:P[k]['cod'])=='C70')&(M.cap>2000)].n.sum())
Q['Q19']=int(ma[ma.folio=='F31821'].alm.iloc[0])
ks={k for k,v in P.items() if v['w'] and v['w']>10927}; Q['Q20']=len(set(M[(M.reg=='Oriente')&M.p.isin(ks)].p))
print([ (k,v['w']) for k,v in P.items() if v['w'] and abs(v['w']-10927)<1])
print(json.dumps(Q,ensure_ascii=False,indent=0))
json.dump(Q,open('resp.json','w'),ensure_ascii=False)
