import pandas as pd, numpy as np
A=pd.read_csv('registro_A.csv'); B=pd.read_csv('registro_B.csv'); Z=pd.read_csv('zona_x.csv')
print(A.describe(), B.describe(), Z.describe())
print(A.tipo.value_counts(), B.tipo.value_counts())
b=B.hora_B.values; print(np.sort(np.diff(b))[-5:], b[np.argsort(np.diff(b))[-3:]])
