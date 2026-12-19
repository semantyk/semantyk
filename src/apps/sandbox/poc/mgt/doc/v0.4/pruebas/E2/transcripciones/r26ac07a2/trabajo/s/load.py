import pandas as pd, numpy as np
d='/tmp/e2/r26ac07a2/'
def load():
    E=pd.read_csv(d+'encuesta_establecimientos.csv').set_index('region').ocupados
    H=pd.read_csv(d+'encuesta_hogares.csv').set_index('region').ocupados
    P=pd.read_csv(d+'padron_autoconsumo.csv').set_index('region').productores_autoconsumo
    R=pd.read_csv(d+'regiones.csv').set_index('region')
    df=R.copy(); df['E']=E; df['H']=H; df['P']=P
    df['A']=df.H-df.E
    df['sdA']=np.sqrt((0.015*df.H)**2+(0.004*df.E)**2)
    return df
