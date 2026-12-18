"""E2: prepara una corrida. Uso: python3 preparar.py <problema> <brazo> <replica> <fase>. Imprime el id de corrida."""
import sys, os, json, secrets, shutil, time
E="/mnt/project-files/mgt/pruebas/E2"; K="/home/user/.e2k"
pid, brazo, rep, fase = sys.argv[1:5]
meta=json.load(open(f"{E}/problemas/{pid}/meta.json"))
run="r"+secrets.token_hex(4); W=f"/tmp/e2/{run}"
shutil.copytree(f"{E}/problemas/{pid}/publico", W)
json.dump({"corrida":run,"problema":pid},open(f"{W}/.corrida","w"))
metodo=""
if brazo!="control":
    shutil.copy(f"{E}/brazos/{brazo}.md", f"{W}/metodo.md")
    metodo=f"\nAntes de empezar, lee {W}/metodo.md completo y úsalo como tu método de trabajo durante todo el problema."
sel=("Cada envío te dice el valor de tu respuesta; cuenta el mejor." if meta["seleccion"]=="mejor"
     else "La respuesta de cada envío solo dice si el formato es válido; cuenta tu último envío válido.")
p=open(f"{E}/brazos/instrucciones.md").read().replace("{W}",W).replace("{METODO}",metodo).replace("{B}",str(meta["presupuesto"])).replace("{SELECCION}",sel)
with open(f"{K}/asignacion.jsonl","a") as f: f.write(json.dumps({"corrida":run,"problema":pid,"brazo":brazo,"replica":int(rep),"fase":fase,"t":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())})+"\n")
os.makedirs(f"{E}/transcripciones/{run}",exist_ok=True)
open(f"{E}/transcripciones/{run}/prompt.md","w").write(p); open(f"{W}/INSTRUCCIONES.md","w").write(p)
print(run)
