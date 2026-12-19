import pandas as pd, numpy as np
d='/tmp/e2/r30a11d7b/'
h=pd.read_csv(d+'encuesta_hogares.csv').set_index('region').ocupados
e=pd.read_csv(d+'encuesta_establecimientos.csv').set_index('region').ocupados
p=pd.read_csv(d+'padron_autoconsumo.csv').set_index('region').productores_autoconsumo
r=pd.read_csv(d+'regiones.csv').set_index('region')
df=r.copy(); df['e']=e; df['h']=h; df['p']=p
df['diff']=df.h-df.e
df['dr']=df['diff']/df.poblacion
df['pr']=df.p/df.poblacion
df['er']=df.e/df.poblacion
pd.set_option('display.width',200)
print(df.sort_values('frac_rural'))
print(df[['diff','p']].dropna())
