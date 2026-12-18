import pandas as pd, unicodedata, json, collections
D='/tmp/e1/c0cc691ff/'
def n(s): return ''.join(c for c in unicodedata.normalize('NFD',str(s)) if unicodedata.category(c)!='Mn').upper().strip()
pa=pd.read_csv(D+'sistema_A/productos.csv',dtype=str,keep_default_na=False)
ma=pd.read_csv(D+'sistema_A/movimientos.csv',dtype=str,keep_default_na=False)
cb=pd.read_csv(D+'sistema_B/catalogo.csv',dtype=str,keep_default_na=False)
cat=pd.read_csv(D+'sistema_B/categorias.csv',dtype=str,keep_default_na=False)
per=pd.read_csv(D+'sistema_B/personal.csv',dtype=str,keep_default_na=False)
alm=pd.read_csv(D+'sistema_B/almacenes.csv',dtype=str,keep_default_na=False)
rm=pd.read_csv(D+'sistema_B/resumen_mensual.csv',dtype=str,keep_default_na=False)
catname={r.cod_cat:r.nombre_cat for r in cat.itertuples()}
catcode={v:k for k,v in catname.items()}
# products
A={}
for r in pa.itertuples():
    A[r.codigo]=dict(name=n(r.descripcion),cat=catcode.get(n(r.categoria),'??'+r.categoria),w=float(r.peso_kg)*1000 if r.peso_kg else None,tec=[t for t in r.tecnicos.split('; ') if t])
B={}
for r in cb.itertuples():
    B[r.id_producto]=dict(name=n(r.nombre),cat=r.cod_cat,w=float(r.peso_g) if r.peso_g else None)
# warehouses
almB={n(r.nombre).replace('ALM-',''):r.id_almacen for r in alm.itertuples()}
AL={r.id_almacen:dict(reg=r.region,cap=int(r.capacidad),resp=r.id_responsable) for r in alm.itertuples()}
def wh(s): return almB[n(s).replace('ALMACEN ','')] if s else None
ma['alm']=ma.almacen.map(wh); ma['per']=ma.fecha.str[:7]; ma['u']=ma.unidades.astype(int)
# per-product signatures
sigA={c:collections.Counter() for c in A}
for r in ma.itertuples(): sigA[r.codigo_producto][(r.alm,r.per)]+=r.u
sigB={p:collections.Counter() for p in B}
for r in rm.itertuples(): sigB[r.id_producto][(r.id_almacen,r.periodo[:4]+'-'+r.periodo[4:])]+=int(r.total_unidades)
# match by name candidates, score by signature overlap
match={}
for a in A:
    cands=[b for b in B if B[b]['name']==A[a]['name']]
    best=None;bs=-1
    for b in cands:
        s=sum(min(sigA[a][k],sigB[b][k]) for k in sigA[a])
        if A[a]['w'] and B[b]['w'] and abs(A[a]['w']-B[b]['w'])>0.5: s-=1000
        if s>bs: bs,best=s,b
    print(a,A[a]['name'],cands,best,bs, A[a]['cat'], B[best]['cat'] if best else '', A[a]['w'], B[best]['w'] if best else '')
    if best: match[a]=best
print(len(match), len(set(match.values())))
print('--- diffs')
cnt={}
for r in rm.itertuples(): cnt[(r.id_producto,r.id_almacen,r.periodo[:4]+'-'+r.periodo[4:])]=int(r.num_movimientos)
for a,b in match.items():
    keys=set(sigA[a])|set(sigB[b])
    for k in sorted(keys,key=str):
        if sigA[a][k]!=sigB[b][k]: print(a,b,k,'A',sigA[a][k],'B',sigB[b][k])
for b in B:
    if b not in match.values(): print('Bonly',b,dict(sigB[b]))
for a in A:
    if a not in match: print('Aonly',a,dict(sigA[a]))
print('--- answers')
# persons
pid={}
for r in per.itertuples():
    sur,first=r.nombre_completo.split(', ')
    pid[n(first+' '+sur)]=r.id_persona
city={r.id_persona:r.ciudad for r in per.itertuples()}
for a in A:
    A[a]['tp']=[pid[n(t)] for t in A[a]['tec']]
alltec=set(t for a in A for t in A[a]['tec'])
print('unmatched techs',[t for t in alltec if n(t) not in pid])
# fill missing almacen
fill={('SKU-0426','2031-06'):'27',('SKU-0693','2031-04'):'63',('SKU-0727','2031-03'):'16',('SKU-0877','2031-05'):'61'}
mov=[]  # (prodkey, alm, period, units, folio)
inv={b:a for a,b in match.items()}
def key_a(a): return 'A:'+a
def key_b(b): return 'A:'+inv[b] if b in inv else 'B:'+b
for r in ma.itertuples():
    al=r.alm if isinstance(r.alm,str) else fill[(r.codigo_producto,r.per)]
    mov.append((key_a(r.codigo_producto),al,r.per,r.u,r.folio))
for r in rm.itertuples():
    if r.id_producto not in inv:
        assert r.num_movimientos=='1'
        mov.append((key_b(r.id_producto),r.id_almacen,r.periodo[:4]+'-'+r.periodo[4:],int(r.total_unidades),None))
# products unified
P={}
for a in A:
    b=match.get(a)
    w=A[a]['w'] if A[a]['w'] is not None else (B[b]['w'] if b else None)
    P[key_a(a)]=dict(cat=A[a]['cat'] if not b else B[b]['cat'],w=w,tp=A[a]['tp'],codigo=a)
for b in B:
    if b not in inv: P[key_b(b)]=dict(cat=B[b]['cat'],w=B[b]['w'],tp=[],codigo=None)
Q={}
Q['Q1']=len(P); Q['Q2']=len(match)
Q['Q3']=sorted(int(b) for b in B if b not in inv)
Q['Q4']=sorted(a for a in A if a not in match)
Q['Q5']=sum(p['w'] for p in P.values() if p['cat']=='C63' and p['w'] is not None)/1000
Q['Q6']=sum(m[3] for m in mov if m[2]=='2031-06' and AL[m[1]]['reg']=='Oriente')
tot=collections.Counter()
for m in mov: tot[m[1]]+=m[3]
print('alm totals',tot.most_common(4))
Q['Q7']=int(AL[tot.most_common(1)[0][0]]['resp'])
r68=AL['68']['resp']
Q['Q8']=sorted(a for a in A if r68 in A[a]['tp'])
resp=set(v['resp'] for v in AL.values())
Q['Q9']=len(resp & set(t for a in A for t in A[a]['tp']))
c63tec=set(t for p in P.values() if p['cat']=='C63' for t in p['tp'])
Q['Q10']=sorted(int(t) for t in c63tec if city[t]=='Valle Garza')
ws=[P[k]['w'] for k in P if '72' in P[k]['tp'] and P[k]['w'] is not None]
print('Q11 ws',ws,[k for k in P if '72' in P[k]['tp']])
Q['Q11']=sum(ws)/len(ws)
Q['Q12']=sum(m[3] for m in mov if city[AL[m[1]]['resp']]=='Monte Tejón')
nt=collections.Counter()
for m in mov:
    if m[0].startswith('A:') and AL[m[1]]['reg']=='Norte': nt[m[0][2:]]+=m[3]
print('Q13',nt.most_common(3))
Q['Q13']=nt.most_common(1)[0][0]
pairs=set()
for m in mov:
    if m[0].startswith('A:'):
        r=AL[m[1]]['resp']
        if r in P[m[0]]['tp']: pairs.add((m[0],r))
Q['Q14']=len(pairs)
Q['Q15']=sorted(set(int(m[1]) for m in mov if '26' in P[m[0]]['tp']))
nos=[P[key_a(a)]['w'] for a in A if not A[a]['tp']]
print('Q16',[(a,P[key_a(a)]['w']) for a in A if not A[a]['tp']])
Q['Q16']=sum(w for w in nos if w is not None)
pt=collections.Counter()
for m in mov:
    if AL[m[1]]['reg']=='Poniente': pt[m[2]]+=m[3]
print('Q17',pt.most_common())
Q['Q17']=pt.most_common(1)[0][0]
Q['Q18']=sum(1 for m in mov if P[m[0]]['cat']=='C70' and AL[m[1]]['cap']>2000)
Q['Q19']=int([m[1] for m in mov if m[4]=='F31821'][0])
Q['Q20']=len(set(m[0] for m in mov if AL[m[1]]['reg']=='Oriente' and P[m[0]]['w'] is not None and P[m[0]]['w']>10927+1e-9))
print(len(mov))
print(json.dumps(Q,ensure_ascii=False,indent=0))
json.dump(Q,open('/tmp/e1/c0cc691ff/work/resp.json','w'),ensure_ascii=False)
