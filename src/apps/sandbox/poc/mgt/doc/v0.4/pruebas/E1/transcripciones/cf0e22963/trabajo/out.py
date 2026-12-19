import pandas as pd, numpy as np, json, sys
d=pd.read_csv(sys.argv[1]); thr=float(sys.argv[2]); out=sys.argv[3]
Al=pd.read_csv('alertas.csv'); al=Al.merge(d,on=['sitio','mes'],how='left')
assert al.P.notna().all() and len(al)==150
alerts=[dict(sitio=r.sitio,mes=int(r.mes),alerta=bool(r.P>thr)) for r in al.itertuples()]
med=d.groupby(['sitio','yr']).Ec.mean().reset_index()
medias=[dict(sitio=r.sitio,anio=int(r.yr),media_mg_L=float(round(r.Ec,7))) for r in med.itertuples()]
assert len(medias)==60 and all(np.isfinite(m['media_mg_L']) and m['media_mg_L']>=0 for m in medias)
json.dump(dict(alertas=alerts,medias=medias),open(out,'w'))
print('alerts true',sum(a['alerta'] for a in alerts))
print(al[(al.P>0.05)&(al.P<0.95)][['sitio','mes','P','Ec','hasA']].to_string())
