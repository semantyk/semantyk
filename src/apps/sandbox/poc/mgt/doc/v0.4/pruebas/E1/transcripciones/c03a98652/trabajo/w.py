import numpy as np,pandas as pd
exec(open('best.py').read().split("from scipy.optimize")[0])
p=np.load('best_polar.npy');yp,_=pred(p,zx)
pd.DataFrame({'x':pd.read_csv('zona_x.csv').x,'y':yp}).to_csv('resp.csv',index=False,float_format='%.6g')
