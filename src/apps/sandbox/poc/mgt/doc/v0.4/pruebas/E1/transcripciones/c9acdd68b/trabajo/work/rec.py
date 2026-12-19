exec(open('load.py').read().split('# product matching')[0]); exec('\n'.join(open('load.py').read().split('\n')[open('load.py').read().split('\n').index('A2B={}'):]))
import collections
# compare
agg=collections.defaultdict(lambda:[0,0,[]])
for r in mA.itertuples():
    if r.pid is None: continue
    k=(r.pid,r.alm,r.per); agg[k][0]+=1; agg[k][1]+=int(r.unidades); agg[k][2].append(r.folio)
resd={(r.id_producto,r.id_almacen,r.periodo):(int(r.num_movimientos),int(r.total_unidades)) for r in res.itertuples()}
for k,v in agg.items():
    if resd.get(k)!=(v[0],v[1]): print('A',k,v,resd.get(k))
for k,v in resd.items():
    if k[0] in B2A and (k not in agg or (agg[k][0],agg[k][1])!=v): print('B',k,v, B2A[k[0]])
print('B-only rows', [ (k,v) for k,v in resd.items() if k[0] not in B2A])
print('A-only movs', mA[mA.pid.isna()].to_string())
