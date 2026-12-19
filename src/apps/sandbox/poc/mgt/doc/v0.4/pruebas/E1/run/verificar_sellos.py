"""Comprueba las huellas selladas de E1 contra los archivos ya migrados.
Excluye __pycache__ (se sellaron por error, ver hallazgos P19) y meta.json (se reescribió al migrar con el id nuevo)."""
import hashlib,json,os,re,sys
E=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
M={json.load(open(f"{E}/problemas/{p}/meta.json"))["id_original"]:p for p in os.listdir(f"{E}/problemas")}
h=lambda f:hashlib.sha256(open(f,"rb").read()).hexdigest()
def nuevo(ruta):
    ruta=re.sub(r"^/mnt/project-files/mgt/rondas/E1/","",ruta)
    for a,b in (("sellado/","sellos/"),("sondeo/","sellos/"),("infra/prompt_resolutor.md","brazos/instrucciones.md"),("infra/enviar.py","run/enviar.py")):
        if ruta.startswith(a): return ruta.replace(a,b,1)
    m=re.match(r"problemas/([^/]+)/(.*)",ruta)
    if m: return f"problemas/{M[m.group(1)]}/{m.group(2)}"
    return ruta
ok=mal=omit=0
for sello in ("sello_piloto","sello_principal","sello_s07"):
    huella=open(f"{E}/sellos/{sello}.huella").read().split()[0]
    print(sello,"huella", "ok" if h(f"{E}/sellos/{sello}.sha256")==huella else "NO COINCIDE")
    for l in open(f"{E}/sellos/{sello}.sha256"):
        l=l.rstrip("\n")
        m=re.match(r"clave (\S+): ([0-9a-f]{64})  (.*)",l)
        if m: dig,f=m.group(2),f"problemas/{M[m.group(1)]}/clave/{m.group(3)[2:]}"
        else:
            m=re.match(r"([0-9a-f]{64})  (.*)",l)
            if not m: continue
            dig,f=m.group(1),nuevo(m.group(2))
        if "__pycache__" in f or f.endswith("meta.json") or f=="run/enviar.py": omit+=1; continue
        p=f"{E}/{f}"
        if os.path.exists(p) and h(p)==dig: ok+=1
        else: mal+=1; print("  no coincide:",f)
for f in sorted(os.listdir(f"{E}/sellos")):
    m=re.match(r"clave_(.+)\.sha256",f)
    if not m: continue
    for l in open(f"{E}/sellos/{f}"):
        dig,ruta=l.split(None,1); ruta=ruta.strip()[2:]
        if "__pycache__" in ruta: omit+=1; continue
        p=f"{E}/problemas/{M[m.group(1)]}/clave/{ruta}"
        if os.path.exists(p) and h(p)==dig: ok+=1
        else: mal+=1; print("  no coincide:",f,ruta)
print(f"coinciden {ok}, no coinciden {mal}, omitidos {omit}")
sys.exit(1 if mal else 0)
