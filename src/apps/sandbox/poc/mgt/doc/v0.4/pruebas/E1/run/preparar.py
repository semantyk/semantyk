import sys, os, json, secrets, shutil, time
R="/mnt/project-files/mgt/rondas/E1"; K="/home/user/.e1k"
pid, brazo, rep = sys.argv[1], sys.argv[2], sys.argv[3]
meta=json.load(open(f"{R}/problemas/{pid}/meta.json"))
run="c"+secrets.token_hex(4); W=f"/tmp/e1/{run}"
shutil.copytree(f"{R}/problemas/{pid}/publico", W)
json.dump({"corrida":run,"problema":pid},open(f"{W}/.corrida","w"))
metodo=""
if brazo in ("mgt","placebo","mgt_adenda"):
    shutil.copy(f"{R}/brazos/{brazo}.md", f"{W}/metodo.md")
    metodo=f"\nAntes de empezar, lee {W}/metodo.md completo y úsalo como tu método de trabajo durante todo el problema."
sel=("Cada envío te dice el valor de tu respuesta; cuenta el mejor." if meta["seleccion"]=="mejor"
     else "La respuesta de cada envío solo dice si el formato es válido; cuenta tu último envío válido.")
p=open(f"{R}/infra/prompt_resolutor.md").read().replace("{W}",W).replace("{METODO}",metodo).replace("{B}",str(meta["presupuesto"])).replace("{SELECCION}",sel)
with open(f"{K}/asignacion.jsonl","a") as f: f.write(json.dumps({"corrida":run,"problema":pid,"brazo":brazo,"rep":rep,"t":time.time()})+"\n")
os.makedirs(f"{R}/corridas/{run}",exist_ok=True)
open(f"{R}/corridas/{run}/prompt.md","w").write(p)
print(run)
