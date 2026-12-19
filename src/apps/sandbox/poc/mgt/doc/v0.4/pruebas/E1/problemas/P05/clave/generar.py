import numpy as np, os
D=os.path.dirname(os.path.abspath(__file__)); r=np.random.default_rng(431)
xa=np.sort(r.uniform(0.2,5.0,45)); ya=2.0+0.8*np.sin(2.7*xa)+0.25*xa + r.normal(0,0.02,45)
xb=np.sort(r.uniform(4.0,12.0,45)); yb=4.1*np.exp(-0.18*xb)+0.9*np.log(xb) + r.normal(0,0.02,45)
np.savetxt(os.path.join(D,"../publico/regimen_A.csv"),np.c_[xa,ya],delimiter=",",header="x,y",comments="",fmt="%.5f")
np.savetxt(os.path.join(D,"../publico/regimen_B.csv"),np.c_[xb,yb],delimiter=",",header="x,y",comments="",fmt="%.5f")
zx=np.linspace(5.5,8.5,13); np.savetxt(os.path.join(D,"../publico/zona_x.csv"),zx,header="x",comments="",fmt="%.3f")
# diagnóstico: en el traslape [4,5] las dos leyes difieren
xo=np.linspace(4,5,5); print("A",2.0+0.8*np.sin(2.7*xo)+0.25*xo); print("B",4.1*np.exp(-0.18*xo)+0.9*np.log(xo))
