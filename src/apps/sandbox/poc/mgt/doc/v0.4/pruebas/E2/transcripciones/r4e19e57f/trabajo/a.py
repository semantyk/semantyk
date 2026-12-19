import pandas as pd, numpy as np
d='/tmp/e2/r4e19e57f/'
r=pd.read_csv(d+'regiones.csv').set_index('region')
E=pd.read_csv(d+'encuesta_establecimientos.csv').set_index('region').ocupados
H=pd.read_csv(d+'encuesta_hogares.csv').set_index('region').ocupados
P=pd.read_csv(d+'padron_autoconsumo.csv').set_index('region').productores_autoconsumo
r['E']=E; r['H']=H; r['P']=P; r['D']=r.H-r.E
r['e_pop']=r.E/r.poblacion; r['d_pop']=r.D/r.poblacion; r['p_pop']=r.P/r.poblacion
r['d_E']=r.D/r.E; r['p_E']=r.P/r.E
pd.set_option('display.width',200)
print(r.sort_values('frac_rural').to_string())
