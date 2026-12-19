import numpy as np
rs=[np.load(f) for f in ['r_v2o_b.npy','r_v2o_c.npy','r_v2o_d.npy']]
print(np.corrcoef(rs))
for i in range(3):
    for j in range(i+1,3): print(i,j,((rs[i]>0.5)!=(rs[j]>0.5)).sum())
np.save('r_ens.npy',np.mean(rs,0))
