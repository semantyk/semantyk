import os, csv, math
D=os.path.dirname(os.path.abspath(__file__))
def calificar(ruta):
    try:
        xs=[float(l) for l in open(os.path.join(D,"../publico/zona_x.csv")).read().split()[1:]]
        yr=[float(l) for l in open(os.path.join(D,"zona_real.csv")).read().split()]
        rows=list(csv.DictReader(open(ruta,encoding="utf-8-sig")))
        if len(rows)!=21: raise ValueError
        yp=[float(r["y"]) for r in rows]; xp=[float(r["x"]) for r in rows]
        if any(not math.isfinite(v) for v in yp) or any(abs(a-b)>1e-3*abs(b) for a,b in zip(xp,xs)): raise ValueError
        e=sum(abs(a-b)/abs(b) for a,b in zip(yp,yr))/21
        ec=float(open(os.path.join(D,"E_CONS.txt")).read())
        return {"q":max(0.0,min(1.0,1-e/ec)),"valido":True,"resuelto":e<0.005,"valor":round(e,5),"retro":"formato válido; se califica al final"}
    except Exception:
        return {"q":0.0,"valido":False,"resuelto":False,"retro":"formato inválido: se espera CSV x,y con las 21 x de zona_x.csv en orden"}
