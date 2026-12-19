import pandas as pd, numpy as np, json
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
f={1:np.exp(0.9388),2:np.exp(-0.528)}
A['v']=pd.to_numeric(A.resultado_mg_L,errors='coerce').fillna(0.005)
B['y']=np.where(B.mes<=12,1,2); B['v']=np.where(B.resultado_ug_L<=1.6,0.0016,B.resultado_ug_L/1000)/B.y.map(f)
d=pd.concat([A[['sitio','mes','v']],B[['sitio','mes','v']]])
d['lv']=np.log(d.v); g=np.exp(d.groupby(['sitio','mes']).lv.mean()).reset_index()
g['anio']=np.where(g.mes<=12,1,2); sm=g.groupby(['sitio','anio']).lv.mean().rename('simple')
r=pd.DataFrame(json.load(open('r_all.json'))['medias']).set_index(['sitio','anio'])
x=r.join(sm); x['rel']=x.simple/x.media_mg_L-1
print(x[abs(x.rel)>0.1].round(4).to_string())
