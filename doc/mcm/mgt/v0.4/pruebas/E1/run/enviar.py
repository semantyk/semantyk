#!/usr/bin/env python3
"""E1: envío de una respuesta al verificador. Uso: e1-enviar <archivo>
Lee la corrida de ./.corrida (en la carpeta de trabajo). Registra cada intento."""
import sys, os, json, time, importlib.util, hashlib, fcntl, traceback
R = "/mnt/project-files/mgt/rondas/E1"
def main():
    if len(sys.argv) != 2:
        print("uso: e1-enviar <archivo_respuesta>"); return
    resp = os.path.abspath(sys.argv[1])
    d = os.getcwd()
    while d != "/" and not os.path.exists(os.path.join(d, ".corrida")):
        d = os.path.dirname(d)
    if not os.path.exists(os.path.join(d, ".corrida")):
        print("error: no encuentro .corrida; ejecuta desde tu carpeta de trabajo"); return
    c = json.load(open(os.path.join(d, ".corrida")))
    run, pid = c["corrida"], c["problema"]
    meta = json.load(open(f"{R}/problemas/{pid}/meta.json"))
    log = f"{R}/registros/{run}.jsonl"
    lock = open(log + ".lock", "a"); fcntl.flock(lock, fcntl.LOCK_EX)
    n = sum(1 for _ in open(log)) if os.path.exists(log) else 0
    if n >= meta["presupuesto"]:
        print(f"presupuesto agotado: {n}/{meta['presupuesto']} envíos usados"); return
    if not os.path.exists(resp):
        print("error: el archivo no existe (no cuenta como intento)"); return
    data = open(resp, "rb").read()
    if len(data) > 5_000_000:
        print("error: archivo de más de 5 MB (no cuenta como intento)"); return
    spec = importlib.util.spec_from_file_location("v", f"/home/user/.e1k/problemas/{pid}/clave/verificar.py")
    t0 = time.time()
    try:
        v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
        res = v.calificar(resp)
    except Exception as e:
        res = {"q": 0.0, "valido": False, "resuelto": False, "retro": "respuesta inválida (error al leerla)",
               "error_interno": traceback.format_exc()[-800:]}
    rec = {"corrida": run, "problema": pid, "intento": n + 1, "t": time.time(), "seg_verif": round(time.time()-t0,2),
           "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data), **res}
    os.makedirs(f"{R}/corridas/{run}/envios", exist_ok=True)
    open(f"{R}/corridas/{run}/envios/{n+1:02d}_{os.path.basename(resp)}", "wb").write(data)
    with open(log, "a") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"intento {n+1}/{meta['presupuesto']}: {res.get('retro','')}")
main()
