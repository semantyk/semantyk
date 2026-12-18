"""Calibración de E17. Referencias:
- testigo: testigo.json (AG largo, 4 procesos, varias rondas).
- base: SGS serial con la tarea disponible de menor índice (define v_base; q = 0).
- ingenua: SGS serial con la regla de prioridad clásica LFT (menor tiempo de fin más tardío).
- identificable: AG de listas de actividades con SGS + FBI en un proceso, solo datos públicos (90 s).
Uso: python3 calibrar.py [segundos_identificable]"""
import os, sys, json, tempfile, importlib.util
import numpy as np
from rcpsp import sgs, orden_prioridad, lft, genetico, duracion
from generar import leer

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E17/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp(); SEG = float(sys.argv[1]) if len(sys.argv) > 1 else 90
d, r, R, pred = leer(PUB); n = len(d)


def corto(x):
    return {"q": round(x["q"], 4), "valido": x["valido"], "valor": x.get("valor"), "retro": x["retro"]}


def escribir(nom, S):
    p = os.path.join(TMP, nom); json.dump({"inicio": [int(t) for t in S]}, open(p, "w")); return p


print("testigo:", corto(v.calificar(os.path.join(AQUI, "testigo.json"))))
print("base (SGS serial, menor índice):", corto(v.calificar(escribir("base.json", sgs(orden_prioridad(pred, list(range(n))), d, r, R, pred)))))
print("ingenua (SGS serial, regla LFT):", corto(v.calificar(escribir("ing.json", sgs(orden_prioridad(pred, lft(d, pred)), d, r, R, pred)))))
S, m = genetico(d, r, R, pred, SEG, np.random.default_rng(5))
print(f"identificable (AG + FBI, {SEG:.0f} s):", corto(v.calificar(escribir("id.json", S))))
lbr = max(int(np.ceil((r[:, k] * d).sum() / R[k])) for k in range(len(R)))
print("cota inferior por recursos:", lbr)
S0 = json.load(open(os.path.join(AQUI, "testigo.json")))["inicio"]
mal_prec = list(S0); j = next(j for j in range(n) if pred[j]); mal_prec[j] = S0[pred[j][0]]
casos = {"vacio.json": "", "corto.json": json.dumps({"inicio": [0, 1]}), "todo_cero.json": json.dumps({"inicio": [0] * n}),
         "precedencia.json": json.dumps({"inicio": mal_prec}), "negativo.json": json.dumps({"inicio": [-1] * n})}
for nom, c in casos.items():
    p = os.path.join(TMP, nom); open(p, "w").write(c); print(f"inválida {nom}:", corto(v.calificar(p)))
print("inexistente:", corto(v.calificar(os.path.join(TMP, "x.json"))))
