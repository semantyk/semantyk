"""Prueba con SAT (pysat/CaDiCaL) si E19 admite una coloración con k colores. Uso: python3 sat_k.py k segundos.
Si es UNSAT con k = v_testigo − 1, marca optimo_probado en referencias.json; si es SAT, guarda la coloración."""
import os, sys, json, time
from testigo import sat, datos

AQUI = os.path.dirname(os.path.abspath(__file__))
k, seg = int(sys.argv[1]), float(sys.argv[2])
n, P, N = datos(); t = time.time()
est, c = sat(n, P, k, seg); print("k =", k, est, round(time.time() - t, 1), "s", flush=True)
ref = json.load(open(os.path.join(AQUI, "referencias.json")))
if est == "SAT" and k < ref["v_testigo"]:
    ref["v_testigo"] = k; json.dump({"color": c}, open(os.path.join(AQUI, "testigo.json"), "w"))
if est.startswith("UNSAT") and k == ref["v_testigo"] - 1:
    ref["optimo_probado"] = True
json.dump(ref, open(os.path.join(AQUI, "referencias.json"), "w"), indent=1)
