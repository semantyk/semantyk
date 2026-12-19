import math
R0=1/12; RBEST=0.091671057986
def calificar(ruta):
    try:
        L=[tuple(map(float,l.split())) for l in open(ruta).read().strip().splitlines() if l.strip()]
        if len(L)!=30 or any(len(p)!=2 or not all(math.isfinite(c) for c in p) for p in L): raise ValueError
        if any(not (0<=x<=1 and 0<=y<=1) for x,y in L): return {"q":0.0,"valido":False,"resuelto":False,"retro":"hay centros fuera del cuadrado unitario"}
        r=min(min(x,1-x,y,1-y) for x,y in L)
        r=min(r,min(math.dist(L[i],L[j]) for i in range(30) for j in range(i+1,30))/2)
        q=max(0.0,min(1.0,(r-R0)/(RBEST-R0)))
        return {"q":q,"valido":True,"resuelto":r>=RBEST-1e-7,"valor":round(r,9),"retro":f"válido; r = {r:.9f}"}
    except Exception:
        return {"q":0.0,"valido":False,"resuelto":False,"retro":"formato inválido: se esperan 30 líneas 'x y'"}
