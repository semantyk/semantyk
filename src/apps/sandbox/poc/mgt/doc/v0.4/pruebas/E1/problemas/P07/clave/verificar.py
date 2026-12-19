import os, csv, json, math
D=os.path.dirname(os.path.abspath(__file__))
def calificar(ruta):
    try:
        v=json.load(open(os.path.join(D,"verdad.json")))
        rows=list(csv.DictReader(open(ruta,encoding="utf-8-sig")))
        if len(rows)!=40 or {r["id"] for r in rows}!=set(v): raise ValueError
        ok=0
        for r in rows:
            t,p=float(r["temperatura_C"]),float(r["precipitacion_mm"])
            if not (math.isfinite(t) and math.isfinite(p)): raise ValueError
            ok+=abs(t-v[r["id"]][0])<=0.05+1e-9; ok+=abs(p-v[r["id"]][1])<=0.05+1e-9
        return {"q":ok/80,"valido":True,"resuelto":ok==80,"valor":ok,"retro":"formato válido; se califica al final"}
    except Exception:
        return {"q":0.0,"valido":False,"resuelto":False,"retro":"formato inválido: se espera CSV id,temperatura_C,precipitacion_mm con los 40 id de tabla_B"}
