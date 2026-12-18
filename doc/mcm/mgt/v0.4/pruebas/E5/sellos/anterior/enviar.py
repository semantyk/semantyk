#!/usr/bin/env python3
"""E5: envío de una respuesta al verificador. Uso: e5-enviar <archivo>. Lee la corrida de ./.corrida."""
import sys, os, json, time, importlib.util, hashlib, fcntl, traceback
E = "/mnt/project-files/mgt/pruebas/E5"; K = "/home/user/.e5k"
def main():
    if len(sys.argv) != 2: print("uso: e5-enviar <archivo_respuesta>"); return
    resp = os.path.abspath(sys.argv[1]); d = os.getcwd()
    while d != "/" and not os.path.exists(os.path.join(d, ".corrida")): d = os.path.dirname(d)
    if not os.path.exists(os.path.join(d, ".corrida")): print("error: no encuentro .corrida; ejecuta desde tu carpeta de trabajo"); return
    c = json.load(open(os.path.join(d, ".corrida"))); run, pid = c["corrida"], c["problema"]
    meta = json.load(open(f"{E}/problemas/{pid}/meta.json")); log = f"{E}/registros/{run}.jsonl"
    lock = open(f"{K}/{run}.lock", "a"); fcntl.flock(lock, fcntl.LOCK_EX)
    n = sum(1 for _ in open(log)) if os.path.exists(log) else 0
    if n >= meta["presupuesto"]: print(f"presupuesto agotado: {n}/{meta['presupuesto']} envíos usados"); return
    if not os.path.exists(resp): print("error: el archivo no existe (no cuenta como intento)"); return
    rv = os.path.join(d, "revision", f"{n+1:02d}.md")
    if not os.path.exists(rv): print(f"error: falta la revisión revision/{n+1:02d}.md (no cuenta como intento)"); return
    txt = open(rv, encoding="utf-8", errors="replace").read()
    br = [json.loads(l)["brazo"] for l in open(f"{K}/asignacion.jsonl") if json.loads(l)["corrida"] == run][-1]
    tit = [l.strip() for l in open(f"{E}/brazos/revisor_{br}.md", encoding="utf-8").read().splitlines() if l.startswith("## ")]
    falta = [t for t in tit if t not in txt]
    if falta or len(txt.split()) < 80: print(f"error: la revisión revision/{n+1:02d}.md necesita las cinco secciones con sus títulos y al menos 80 palabras (no cuenta como intento)"); return
    os.makedirs(f"{E}/transcripciones/{run}/revision", exist_ok=True); open(f"{E}/transcripciones/{run}/revision/{n+1:02d}.md", "w").write(txt)
    data = open(resp, "rb").read()
    if len(data) > 5_000_000: print("error: archivo de más de 5 MB (no cuenta como intento)"); return
    spec = importlib.util.spec_from_file_location("v", f"{K}/verificar.py"); t0 = time.time()
    try:
        v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v); res = v.calificar(resp, pid)
    except Exception:
        res = {"q": 0.0, "valido": False, "resuelto": False, "retro": "respuesta inválida (error al leerla)", "error_interno": traceback.format_exc()[-800:]}
    if res.get("no_cuenta"):
        print(res.get("retro","")); return
    rec = {"corrida": run, "problema": pid, "intento": n + 1, "t": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "seg_verif": round(time.time()-t0, 2),
           "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data), **res}
    os.makedirs(f"{E}/transcripciones/{run}/envios", exist_ok=True)
    open(f"{E}/transcripciones/{run}/envios/{n+1:02d}_{os.path.basename(resp)}", "wb").write(data)
    with open(log, "a") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"intento {n+1}/{meta['presupuesto']}: {res.get('retro','')}")
main()
