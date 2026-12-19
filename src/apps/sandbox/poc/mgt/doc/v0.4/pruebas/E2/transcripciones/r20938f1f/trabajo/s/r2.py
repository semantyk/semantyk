exec(open('/tmp/e2/r20938f1f/s/m.py').read().split("SWAP=")[0])
SWAP={'L3'}
sel=pd.read_csv(D+'r1.csv')
ma=set(sel.id_a); mb=set(sel.id_b)
ua=[a for a in A.to_dict('records') if a['id_a'] not in ma]
ub=[b for b in B.to_dict('records') if b['id_b'] not in mb]
print(len(ua),len(ub))
out=[]
for a in ua:
    for b in ub:
        ds=dsc(a['f'],b['f'])
        if ds<0.75: continue
        ns=nsc(a['nom'],b['nom']); aps=asc(a['p'],a['mt'],b['ap'],b['lote'] in SWAP)
        ms=a['mun']==b['mun']
        if ns+aps<0.9: continue
        out.append((round(ns+aps+ms*0.3+ds,2),a['id_a'],a['nombre'],a['ap_paterno'],a['ap_materno'],a['fecha_nac'],a['mun'],'|',b['id_b'],b['lote'],b['nombre'],b['apellidos'],b['nacimiento'],b['municipio'],round(ns,2),round(aps,2)))
out.sort(reverse=True)
for o in out[:60]: print(*o)
