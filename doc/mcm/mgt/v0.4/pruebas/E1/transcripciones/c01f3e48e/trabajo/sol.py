import pandas as pd, unicodedata
def norm(s):
    s=unicodedata.normalize('NFKD',s.strip().upper())
    return ' '.join(''.join(c for c in s if not unicodedata.combining(c)).split())
A=pd.read_csv('tabla_A.csv',sep=';'); B=pd.read_csv('tabla_B.csv')
A['k']=A.estacion.map(norm); B['k']=B.nombre.map(norm)
assert A.k.is_unique and B.k.is_unique
M=B.merge(A,on='k',how='outer',indicator=True)
print(M._merge.value_counts())
M['temperatura_C']=((M.temperatura_media_F-32)*5/9).round(3)
M['precipitacion_mm']=(M.precipitacion_in*25.4).round(3)
M=M.sort_values('id')
M[['id','temperatura_C','precipitacion_mm']].to_csv('respuesta.csv',index=False)
print(M[['id','nombre','estacion','temperatura_media_F','temperatura_C','precipitacion_in','precipitacion_mm']].to_string())
