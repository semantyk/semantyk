exec(open('load.py').read().split('# product matching')[0]); exec('\n'.join(open('load.py').read().split('\n')[open('load.py').read().split('\n').index('A2B={}'):]))
import collections
resd={(r.id_producto,r.id_almacen,r.periodo):(int(r.num_movimientos),int(r.total_unidades)) for r in res.itertuples()}
# fill missing almacen
for i,r in mA.iterrows():
    if r.alm is None or r.alm!=r.alm:
        cands=[k for k,v in resd.items() if k[0]==r.pid and k[2]==r.per]
        # choose row whose count isn't covered by other A movements
        sel=[]
        for k in cands:
            have=mA[(mA.pid==k[0])&(mA.alm==k[1])&(mA.per==k[2])]
            if resd[k][0]-len(have)>=1 and resd[k][1]-have.unidades.astype(int).sum()==int(r.unidades): sel.append(k)
        assert len(sel)==1,(r.folio,sel); mA.at[i,'alm']=sel[0][1]
# product entity keyed: 'A:code' if A-only else 'B:id'
def ent_of_A(c): return 'B:'+A2B[c] if c in A2B else 'A:'+c
prods={}
for a in pA.itertuples():
    e=ent_of_A(a.codigo); prods[e]=dict(codeA=a.codigo,w=round(float(a.peso_kg)*1000) if a.peso_kg else None,cat=catname.get(norm(a.categoria)),tec=[t.strip() for t in a.tecnicos.split(';') if t.strip()])
for b in cat.itertuples():
    e='B:'+b.id_producto; d=prods.setdefault(e,dict(codeA=None,w=None,cat=None,tec=[]))
    if b.peso_g:
        if d['w'] is not None: assert d['w']==int(b.peso_g)
        d['w']=int(b.peso_g)
    if d['cat']: assert d['cat']==b.cod_cat
    d['cat']=b.cod_cat
assert all(d['cat'] for d in prods.values())
# persons
pmap={}
for p in per.itertuples():
    sur,first=p.nombre_completo.split(', '); pmap[norm(first+' '+sur)]=p.id_persona
for d in prods.values():
    d['pid']=[int(pmap[norm(t)]) for t in d['tec']]
# movements: list of (ent, alm, per, n, units)
mov=[]
for r in mA.itertuples(): mov.append((ent_of_A(r.codigo_producto),r.alm,r.per,1,int(r.unidades),r.folio))
for k,v in resd.items():
    if k[0] not in B2A: mov.append(('B:'+k[0],k[1],k[2],v[0],v[1],None))
A=({r.id_almacen:r for r in alm.itertuples()})
reg=lambda a:A[a].region; resp=lambda a:int(A[a].id_responsable)
city={int(p.id_persona):p.ciudad for p in per.itertuples()}
Q={}
Q['Q1']=len(prods); Q['Q2']=len(A2B)
Q['Q3']=sorted(int(e[2:]) for e,d in prods.items() if d['codeA'] is None)
Q['Q4']=sorted(d['codeA'] for e,d in prods.items() if e.startswith('A:'))
w63=[d['w'] for d in prods.values() if d['cat']=='C63']; assert None not in w63
Q['Q5']=sum(w63)/1000
Q['Q6']=sum(m[4] for m in mov if m[2]=='203106' and reg(m[1])=='Oriente')
tot=collections.Counter()
for m in mov: tot[m[1]]+=m[4]
print(tot.most_common(4))
Q['Q7']=resp(tot.most_common(1)[0][0])
p68=resp('68')
Q['Q8']=sorted(d['codeA'] for d in prods.values() if d['codeA'] and p68 in d['pid'])
resps={resp(a) for a in A}; tecs={p for d in prods.values() for p in d['pid']}
Q['Q9']=len(resps&tecs)
Q['Q10']=sorted({p for d in prods.values() if d['cat']=='C63' for p in d['pid'] if city[p]=='Valle Garza'})
ws=[d['w'] for d in prods.values() if 72 in d['pid']]; print('Q11',ws); Q['Q11']=sum(ws)/len(ws)
Q['Q12']=sum(m[4] for m in mov if city[resp(m[1])]=='Monte Tejón')
tn=collections.Counter()
for m in mov:
    if prods[m[0]]['codeA'] and reg(m[1])=='Norte': tn[prods[m[0]]['codeA']]+=m[4]
print(tn.most_common(3)); Q['Q13']=tn.most_common(1)[0][0]
pairs=set()
for m in mov:
    d=prods[m[0]]
    if d['codeA'] and resp(m[1]) in d['pid']: pairs.add((d['codeA'],resp(m[1])))
Q['Q14']=len(pairs); print(sorted(pairs))
Q['Q15']=sorted({int(m[1]) for m in mov if 26 in prods[m[0]]['pid']})
ws=[d['w'] for d in prods.values() if d['codeA'] and not d['pid']]; print('Q16',ws); Q['Q16']=sum(ws)
tp=collections.Counter()
for m in mov:
    if reg(m[1])=='Poniente': tp[m[2]]+=m[4]
print(tp.most_common()); k=tp.most_common(1)[0][0]; Q['Q17']=k[:4]+'-'+k[4:]
Q['Q18']=sum(m[3] for m in mov if prods[m[0]]['cat']=='C70' and int(A[m[1]].capacidad)>2000)
Q['Q19']=int([m for m in mov if m[5]=='F31821'][0][1])
print('nullw',[e for e,d in prods.items() if d['w'] is None])
Q['Q20']=len({m[0] for m in mov if reg(m[1])=='Oriente' and prods[m[0]]['w'] is not None and prods[m[0]]['w']>10927})
print(json.dumps(Q,ensure_ascii=False,indent=0))
json.dump(Q,open('resp.json','w'),ensure_ascii=False)
