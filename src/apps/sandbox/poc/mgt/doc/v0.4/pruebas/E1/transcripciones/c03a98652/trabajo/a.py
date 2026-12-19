import numpy as np,pandas as pd
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv')
for d,n in((b,'bajo'),(a,'alto')):
    print(n); print(np.c_[d.x,d.y,d.z,d.z/d.x,d.z*d.x,np.log(d.y)][::3])
