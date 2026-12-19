# Califica a ciegas: q por corrida desde los registros, sin leer la asignación de brazos (salvo con --abrir).
import json, glob, os, sys, statistics as st
R="/mnt/project-files/mgt/rondas/E1"; K="/home/user/.e1k"
asig={json.loads(l)["corrida"]:json.loads(l) for l in open(f"{K}/asignacion.jsonl")}
out=[]
for run,a in asig.items():
    pid=a["problema"]; meta=json.load(open(f"{R}/problemas/{pid}/meta.json"))
    log=f"{R}/registros/{run}.jsonl"
    recs=[json.loads(l) for l in open(log)] if os.path.exists(log) else []
    val=[r for r in recs if r.get("valido")]
    if not val: q=0.0; v=None
    elif meta["seleccion"]=="mejor": b=max(val,key=lambda r:r["q"]); q=b["q"]; v=b.get("valor")
    else: b=val[-1]; q=b["q"]; v=b.get("valor")
    errs=sum(1 for r in recs if "error_interno" in r)
    first=next((r["intento"] for r in recs if r.get("resuelto")),None)
    out.append({"corrida":run,"problema":pid,"rep":a["rep"],"envios":len(recs),"q":round(q,4),"valor":v,"intento_resuelto":first,"errores_internos":errs,
                **({"brazo":a["brazo"]} if "--abrir" in sys.argv else {})})
out.sort(key=lambda r:(r["problema"],r["rep"],r["corrida"]))
for r in out: print(json.dumps(r,ensure_ascii=False))
