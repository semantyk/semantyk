import pandas as pd, numpy as np
r=pd.read_csv('regiones.csv').set_index('region')
e=pd.read_csv('encuesta_establecimientos.csv').set_index('region').ocupados
h=pd.read_csv('encuesta_hogares.csv').set_index('region').ocupados
p=pd.read_csv('padron_autoconsumo.csv').set_index('region').productores_autoconsumo
r['e']=e; r['h']=h; r['p']=p
r['A_h']=r.h-r.e
r['ae']=r.e/r.poblacion; r['ah']=r.A_h/r.poblacion; r['ap']=r.p/r.poblacion
pd.set_option('display.width',200)
print(r.sort_values('frac_rural'))
