import pandas as pd, sys
a = pd.read_csv('registro_A.csv', dtype=str).fillna(''); b = pd.read_csv('registro_B.csv', dtype=str).fillna('')
d=pd.read_pickle('d2.pkl'); sel=pd.read_pickle('sel.pkl')
def pr(g):
    for r in g.itertuples():
        A=a.iloc[r.i]; B=b.iloc[r.j]
        print(r.tier, int(r.acc), round(r.sp,2),round(r.sm,2),round(r.ns,2),round(r.ms,2),'|',A.id_a,A.nombre,'/',A.ap_paterno,A.ap_materno,A.fecha_nac,A.municipio,'||',B.id_b,B.lote,B.nombre,'/',B.apellidos,B.nacimiento,B.municipio)
q=sys.argv[1]
if q=='conf':
    c=d[d.acc]; ci=c.groupby('i').filter(lambda g:len(g)>1); cj=c.groupby('j').filter(lambda g:len(g)>1)
    pr(pd.concat([ci,cj]).drop_duplicates(['i','j']).sort_values(['i','j']))
elif q=='acc34':
    pr(sel[sel.tier.isin(['T3','T4'])])
elif q=='miss':
    si=set(sel.i); sj=set(sel.j)
    g=d[(~d.i.isin(si))&(~d.j.isin(sj))&d.tier.isin(['T1','T2','T3'])&(d.sp>=0.6)]
    g=g.sort_values('w',ascending=False).drop_duplicates('j').drop_duplicates('i')
    pr(g.head(int(sys.argv[2])))
