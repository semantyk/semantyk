import math
S0=5.0; SBEST=4.6756
def verts(x,y,t):
    c,s=math.cos(t)/2,math.sin(t)/2
    return [(x+c*a-s*b, y+s*a+c*b) for a,b in ((1,1),(-1,1),(-1,-1),(1,-1))]
def overlap(P,Q,tol=1e-9):
    for poly in (P,Q):
        for i in range(4):
            x1,y1=poly[i]; x2,y2=poly[(i+1)%4]; nx,ny=y2-y1,x1-x2
            a=[nx*px+ny*py for px,py in P]; b=[nx*px+ny*py for px,py in Q]
            nn=math.hypot(nx,ny)
            if max(a)<=min(b)+tol*nn or max(b)<=min(a)+tol*nn: return False
    return True
def calificar(ruta):
    try:
        L=[l.split() for l in open(ruta).read().strip().splitlines() if l.strip()]
        if len(L)!=17 or any(len(r)!=3 for r in L): raise ValueError
        sq=[verts(*map(float,r)) for r in L]
        if any(not math.isfinite(c) for p in sq for v in p for c in v): raise ValueError
        mn=min(c for p in sq for v in p for c in v)
        if mn< -1e-9: return {"q":0.0,"valido":False,"resuelto":False,"retro":f"hay vértices con coordenada negativa ({mn:.3g})"}
        for i in range(17):
            for j in range(i+1,17):
                if overlap(sq[i],sq[j]): return {"q":0.0,"valido":False,"resuelto":False,"retro":f"los cuadrados {i+1} y {j+1} se solapan"}
        s=max(c for p in sq for v in p for c in v)
        q=max(0.0,min(1.0,(S0-s)/(S0-SBEST)))
        return {"q":q,"valido":True,"resuelto":s<=SBEST+1e-4,"valor":round(s,6),"retro":f"válido; lado s = {s:.6f}"}
    except Exception:
        return {"q":0.0,"valido":False,"resuelto":False,"retro":"formato inválido: se esperan 17 líneas 'x y theta'"}
