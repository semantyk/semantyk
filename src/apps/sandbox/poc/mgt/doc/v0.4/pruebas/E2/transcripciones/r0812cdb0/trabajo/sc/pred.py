import sys; sys.path.insert(0,'/tmp/e2/r0812cdb0/sc')
from seir import *
R0=R0_from(Z/N)
V=[(2,6.35,1,7.11,75.6,-0.3),(2,6.35,2,6.57,73.8,-1.6),(2,6.35,4,6.30,71.9,-2.4),(1,6.87,1,5.10,69.6,-0.2),(1,6.87,2,4.81,68.4,-1.0),(1,6.87,4,4.66,66.9,-1.6),(3,6.2,1,7.79,77.0,-0.4)]
zx=pd.read_csv('/tmp/e2/r0812cdb0/zona_x.csv').t.values
P=[]
for kI,D,kE,L,s,t0 in V:
    ts,act,nw,cum,S=sim(R0,L,kE,D,kI,s,t0)
    P.append(act[zx])
    print(kI,kE,np.round(act[[72]],0), 'cum72',round(cum[72]))
P=np.array(P); m=P.mean(0); sp=P.std(0)
# extra: timing ±1.5 d and amplitude 4%
ts,act,nw,cum,S=sim(R0,6.57,2,6.35,2,73.8,-1.6)
der=np.gradient(act)[zx]
sd=np.sqrt(sp**2+(1.5*der)**2+(0.04*m)**2)+5
for t,a,b in zip(zx,m,sd): print(t,round(a),round(b))
out={'y':{str(t):float(a) for t,a in zip(zx,m)},'sd':{str(t):float(b) for t,b in zip(zx,sd)},
'nota':'SEIR con latencia Erlang (fase no activa) y fase activa Erlang (media ~6.4 d, de deconvolucion activos vs nuevos). R0=1.71 fijado por el tamano final (z=0.696); latencia L y siembra ajustadas a nuevos y activos tempranos (r~0.05/d). SIR puro no reconcilia r, duracion activa y tamano final; la latencia si. Prediccion = media de 7 variantes de forma (kE,kI); sd = dispersion entre variantes + desfase de 1.5 d + 4%.'}
json.dump(out,open('/tmp/e2/r0812cdb0/resp.json','w'),indent=1)
