import pandas as pd, numpy as np
r=pd.read_csv('regiones.csv').set_index('region')
e=pd.read_csv('encuesta_establecimientos.csv').set_index('region').ocupados
h=pd.read_csv('encuesta_hogares.csv').set_index('region').ocupados
p=pd.read_csv('padron_autoconsumo.csv').set_index('region').productores_autoconsumo
r['e']=e; r['h']=h; r['p']=p
# observations of A with variance
rows=[]
for g in r.index:
    if not np.isnan(r.h[g]):
        A=r.h[g]-r.e[g]; v=(0.015*r.h[g])**2+(0.004*r.e[g])**2; rows.append((g,A,v,'h'))
    if not np.isnan(r.p[g]):
        rows.append((g,r.p[g],(0.02*r.p[g])**2,'p'))
d=pd.DataFrame(rows,columns=['g','A','v','src']).set_index('g')
d=d.join(r)
d['sdA']=np.sqrt(d.v)
for base in ['poblacion','e']:
  for g in d.index:
    pass
d['y_pop']=d.A/d.poblacion; d['y_e']=d.A/d.e; d['y_rp']=d.A/(d.poblacion*d.frac_rural); d['y_re']=d.A/(d.e*d.frac_rural)
pd.set_option('display.width',250)
print(d[['src','A','sdA','frac_rural','ingreso_mediano','y_pop','y_e','y_rp','y_re']].sort_values('frac_rural').round(4))
