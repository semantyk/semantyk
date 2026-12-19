import os,sys; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from disc import prefijo_valido
L0=None; LMAX=1160
def _L0():
    return int(open(os.path.join(D,"L0.txt")).read())
def calificar(ruta):
    try:
        t=open(ruta).read().split()
        x=[int(a) for a in t]
        if not x or any(v not in (1,-1) for v in x) or len(x)>5000:
            return {"q":0.0,"valido":False,"resuelto":False,"retro":"se esperan entre 1 y 5000 valores, cada uno 1 o -1"}
        L=prefijo_valido(x)
        l0=_L0(); q=max(0.0,min(1.0,(L-l0)/(LMAX-l0)))
        msg=f"prefijo válido de largo {L}"+("" if L==len(x) else f" (la discrepancia pasa de 2 en el término {L+1})")
        return {"q":q,"valido":True,"resuelto":L>=LMAX,"valor":L,"retro":msg}
    except Exception:
        return {"q":0.0,"valido":False,"resuelto":False,"retro":"formato inválido: se esperan enteros 1 o -1"}
