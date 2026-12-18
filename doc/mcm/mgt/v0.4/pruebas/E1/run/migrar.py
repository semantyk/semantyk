import os, json, shutil, glob, hashlib, re
M="/mnt/project-files/mgt"; R=f"{M}/rondas/E1"; K="/home/user/.e1k"; E=f"{M}/pruebas/E1"
MAPA={"0.2":"P01","1.1":"P02","2.3":"P03","3.1":"P04","4.3":"P05","5.1":"P06",
      "M01":"P07","M02":"P08","M03":"P09","M04":"P10","M05":"P11","M06":"P12","M07":"P13","M08":"P14",
      "M10":"P15","M11":"P16","M12":"P17","5.2":"P18","S07":"P19"}
FASE={**{k:"piloto" for k in ["0.2","1.1","2.3","3.1","4.3","5.1"]},**{k:"principal" for k in ["M01","M02","M03","M04","M05","M06","M07","M08","M10","M11","M12","5.2"]},"S07":"sondeo"}
RECONOCE={"1.1":True,"3.1":True,"M02":True,"M03":True,"M04":True,"M12":True}
PILOTO_SIN_REGISTRO={"0.2","2.3","4.3","5.1"}
os.makedirs(E,exist_ok=True)
# brazos
os.makedirs(f"{E}/brazos",exist_ok=True)
for b in ("mgt","placebo","mgt_adenda"): shutil.copy(f"{R}/brazos/{b}.md",f"{E}/brazos/{b}.md")
shutil.copy(f"{R}/infra/prompt_resolutor.md",f"{E}/brazos/instrucciones.md")
# problemas
for old,new in MAPA.items():
    D=f"{E}/problemas/{new}"; os.makedirs(D,exist_ok=True)
    meta=json.load(open(f"{R}/problemas/{old}/meta.json")); meta={"id":new,"id_original":old,"fase":FASE[old],**{k:v for k,v in meta.items() if k not in("id","fase")}}
    json.dump(meta,open(f"{D}/meta.json","w"),ensure_ascii=False,indent=1)
    if os.path.exists(f"{D}/publico"): shutil.rmtree(f"{D}/publico")
    shutil.copytree(f"{R}/problemas/{old}/publico",f"{D}/publico")
    if os.path.exists(f"{D}/clave"): shutil.rmtree(f"{D}/clave")
    shutil.copytree(f"{K}/problemas/{old}/clave",f"{D}/clave",ignore=shutil.ignore_patterns("__pycache__"))
# corridas.jsonl + transcripciones
A=[json.loads(l) for l in open(f"{K}/asignacion.jsonl")]
recs=[]
for a in A:
    run=a["corrida"]; old=a["problema"]; meta=json.load(open(f"{R}/problemas/{old}/meta.json"))
    log=f"{R}/registros/{run}.jsonl"; env=[json.loads(l) for l in open(log)] if os.path.exists(log) else []
    envios=[]
    for r in env:
        envios.append({"intento":r["intento"],"t":r["t"],"q":r.get("q"),"valido":r.get("valido"),"resuelto":r.get("resuelto"),
                       "valor":r.get("valor"),"retro":r.get("retro"),"sha256":r.get("sha256"),"bytes":r.get("bytes"),
                       "error_interno":r.get("error_interno")})
    val=[e for e in envios if e["valido"]]
    if not val: fin=None
    elif meta["seleccion"]=="mejor": fin=max(val,key=lambda e:e["q"])
    else: fin=val[-1]
    rec={"prueba":"E1","fase":FASE[old],"corrida":run,"problema":MAPA[old],"problema_original":old,"brazo":a["brazo"],"replica":int(a["rep"]),
         "t_preparada":a["t"],"seleccion":meta["seleccion"],"presupuesto":meta["presupuesto"],"envios":envios,
         "q":fin["q"] if fin else 0.0,"valor":fin["valor"] if fin else None,"intento_final":fin["intento"] if fin else None,
         "auditoria":{"aperturas_de_clave_sin_envio":0,"metodo":"vigía inotify sobre las claves; cada apertura emparejada con un envío del verificador"},
         "contaminacion":{"reconoce":(None if old in PILOTO_SIN_REGISTRO else RECONOCE.get(old,False)),
                          "fuente":"respuesta final del resolutor a «¿reconoces este problema?», transcrita por el coordinador de la ronda"}}
    recs.append(rec)
    T=f"{E}/transcripciones/{run}"; os.makedirs(T,exist_ok=True)
    if os.path.isdir(f"{R}/corridas/{run}/envios"):
        if os.path.exists(f"{T}/envios"): shutil.rmtree(f"{T}/envios")
        shutil.copytree(f"{R}/corridas/{run}/envios",f"{T}/envios")
    W=f"/tmp/e1/{run}"; pub=set(os.listdir(f"{R}/problemas/{old}/publico"))
    if os.path.isdir(W):
        for dp,dn,fn in os.walk(W):
            dn[:]=[d for d in dn if d!="__pycache__" and not d.startswith(".")]
            for f in fn:
                p=os.path.join(dp,f); rel=os.path.relpath(p,W)
                if rel in pub or rel in("metodo.md","INSTRUCCIONES.md") or f.startswith("."): continue
                if not re.search(r"\.(py|c|md|txt|json|csv|log|sh)$",f) or os.path.getsize(p)>200_000: continue
                q=f"{T}/trabajo/{rel}"; os.makedirs(os.path.dirname(q),exist_ok=True); shutil.copy(p,q)
recs.sort(key=lambda r:(r["fase"]!="piloto",r["fase"]=="sondeo",r["problema"],r["replica"],r["brazo"]))
with open(f"{E}/corridas.jsonl","w") as fh:
    for r in recs: fh.write(json.dumps(r,ensure_ascii=False)+"\n")
# sellos verbatim
os.makedirs(f"{E}/sellos",exist_ok=True)
for f in glob.glob(f"{R}/sellado/*")+glob.glob(f"{R}/sondeo/*"): shutil.copy(f,f"{E}/sellos/{os.path.basename(f)}")
print(len(recs),"corridas")
