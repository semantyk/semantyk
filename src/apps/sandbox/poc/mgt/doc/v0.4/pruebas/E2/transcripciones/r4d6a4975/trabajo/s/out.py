import numpy as np, json, subprocess,sys
exec(open('s/joint.py').read().replace("print(","(lambda *a,**k:None)(").replace("  yz=al","  R.append(al*xz**be); S.append(None) if False else None\n  yz=al").replace("  sd=np.sqrt(np.einsum('ij,jk,ik->i',G,cov,G))","  sd=np.sqrt(np.einsum('ij,jk,ik->i',G,cov,G)); S.append(sd)"),{'R':(R:=[]),'S':(S:=[]),'__name__':'m'})
R=np.array(R);S=np.array(S)
m=R.mean(0); sd=np.sqrt((S**2).mean(0)+R.std(0)**2)
import pandas as pd; Z=pd.read_csv('zona_x.csv')
out={'y':{i:float(round(v,5)) for i,v in zip(Z.id,m)},'sd':{i:float(round(v,5)) for i,v in zip(Z.id,sd)},
'nota':"A: lineal con ganancia y cero libres; su curvatura fija beta=0.621+-0.006 sin depender de calibracion. B: exponente aparente 0.686, no lineal expansiva; con h(u)=u+O(u^2) (exacto en y pequeno) y beta de A se ajusto conjuntamente B=h(alpha x^beta). Reconciliacion: y=alpha x^beta con alpha~4.24, beta~0.621; A=k y/alpha*... (ganancia 0.80, cero 0.84), B=h(y) con h convexa ~ y(1+0.007y). Promedie 5 formas de h; sd incluye dispersion entre modelos."}
json.dump(out,open('resp.json','w'),indent=1); print(out)
