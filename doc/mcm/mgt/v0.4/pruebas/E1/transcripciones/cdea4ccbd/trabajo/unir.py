import pandas as pd, unicodedata
def norm(s):
    s=unicodedata.normalize('NFKD',s.strip()); s=''.join(c for c in s if not unicodedata.combining(c))
    return ' '.join(s.upper().split())
a=pd.read_csv('tabla_A.csv',sep=';'); b=pd.read_csv('tabla_B.csv')
a['k']=a.estacion.map(norm); b['k']=b.nombre.map(norm)
assert a.k.is_unique and b.k.is_unique
m=b.merge(a,on='k',how='inner',validate='1:1'); assert len(m)==40
m['temperatura_C']=((m.temperatura_media_F-32)*5/9).round(4)
m['precipitacion_mm']=(m.precipitacion_in*25.4).round(4)
m.sort_values('id')[['id','temperatura_C','precipitacion_mm']].to_csv('respuesta.csv',index=False)
