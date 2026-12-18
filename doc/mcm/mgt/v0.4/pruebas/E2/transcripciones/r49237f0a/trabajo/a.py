import pandas as pd, numpy as np
d='/tmp/e2/r49237f0a/'
r=pd.read_csv(d+'regiones.csv').set_index('region')
e=pd.read_csv(d+'encuesta_establecimientos.csv').set_index('region').ocupados
h=pd.read_csv(d+'encuesta_hogares.csv').set_index('region').ocupados
p=pd.read_csv(d+'padron_autoconsumo.csv').set_index('region').productores_autoconsumo
r['e']=e; r['h']=h; r['p']=p; r['A']=r.h-r.e
r['er']=r.e/r.poblacion; r['ar']=r.A/r.poblacion; r['pr']=r.p/r.poblacion
r['hr']=r.h/r.poblacion
pd.set_option('display.width',200)
print(r.sort_values('frac_rural').to_string())
