import pandas as pd, numpy as np
d='/tmp/e2/r9e72831c/'
s=pd.read_csv(d+'series.csv'); S=s.pivot(index='unidad',columns='anio',values='valor')
u=pd.read_csv(d+'unidades.csv').set_index('codigo')
def ext(code,year,yrs):
    v=S.loc[code,yrs].values.astype(float); x=np.array(yrs)
    b=np.polyfit(x,np.log(v),1); return np.exp(np.polyval(b,year))
for c,prev in [(2006,range(2000,2006)),(2012,range(2006,2012)),(2018,range(2012,2018))]:
    e=pd.read_csv(d+f'equivalencias_{c}.csv')
    olds=[k for k in u.index if u.loc[k,'vigente_desde']<=c-1<=u.loc[k,'vigente_hasta']]
    news=[k for k in u.index if u.loc[k,'vigente_desde']<=c<=u.loc[k,'vigente_hasta']]
    print('=== ',c,'missing origins',set(olds)-set(e.origen),'missing dests',set(news)-set(e.destino))
    for o,g in e.groupby('origen'):
        fs=g.fraccion.values; print(' ',o,list(zip(g.destino,fs)),'sum',np.nansum(fs)) if (np.isnan(fs).any() or abs(np.nansum(fs)-1)>1e-3) else None
    # check dests
    for nd in news:
        back=ext(nd,c-1,list(range(c,c+4)))
        g=e[e.destino==nd]
        contrib=sum((r.fraccion if not np.isnan(r.fraccion) else np.nan)*S.loc[r.origen,c-1] for r in g.itertuples())
        print(f'   {nd} back={back:.0f} contrib={contrib:.0f} ratio={contrib/back:.3f}', list(g.origen))
