"""Calibración de E20. Referencias:
- testigo: testigo.json (recocido reiniciado largo, 4 procesos, varias rondas).
- base: vecino más cercano factible (define v_base; q = 0).
- ingenua: la base + descenso goloso por intercambio de clientes consecutivos.
- orden por cierre (referencia adicional, peor que la base).
- descenso: vecino más cercano + reubicación golosa de un cliente hasta óptimo local (referencia adicional).
- identificable: recocido simulado reiniciado con penalización del retraso, solo datos públicos, 90 s.
Uso: python3 calibrar.py [segundos_identificable]"""
import os, sys, json, tempfile, importlib.util
import numpy as np
from tw import evaluar, por_cierre, vecino_factible, descenso, descenso_adyacente, ils
from generar import leer

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E20/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp(); SEG = float(sys.argv[1]) if len(sys.argv) > 1 else 90
X, D, s, a, b, H = leer(PUB); n = len(b) - 1


def corto(x):
    return {"q": round(x["q"], 4), "valido": x["valido"], "valor": None if x.get("valor") is None else round(x["valor"], 3), "retro": x["retro"]}


def escribir(nom, r):
    p = os.path.join(TMP, nom); json.dump({"ruta": [int(i) for i in r]}, open(p, "w")); return p


print("testigo:", corto(v.calificar(os.path.join(AQUI, "testigo.json"))))
nn = vecino_factible(D, a, b, s, H)
print("base (vecino más cercano factible):", corto(v.calificar(escribir("nn.json", nn))))
print("ingenua (vecino más cercano + intercambios consecutivos golosos):", corto(v.calificar(escribir("ady.json", descenso_adyacente(nn, D, a, b, s, H)))))
print("orden por cierre:", corto(v.calificar(escribir("edf.json", por_cierre(b)))))
dsc = descenso(nn, D, a, b, s, H)
print("descenso (vecino más cercano + reubicación golosa):", corto(v.calificar(escribir("desc.json", dsc))))
r, d = ils(D, a, b, s, H, dsc, SEG, np.random.default_rng(9))
print(f"identificable (recocido reiniciado, {SEG:.0f} s):", corto(v.calificar(escribir("id.json", r))))
T = json.load(open(os.path.join(AQUI, "testigo.json")))["ruta"]
casos = {"vacio.json": "", "repetido.json": json.dumps({"ruta": [1] * n}), "con_deposito.json": json.dumps({"ruta": [0] + T}),
         "al_reves.json": json.dumps({"ruta": T[::-1]}), "texto.json": json.dumps({"ruta": [str(i) for i in T]})}
for nom, c in casos.items():
    p = os.path.join(TMP, nom); open(p, "w").write(c); print(f"inválida {nom}:", corto(v.calificar(p)))
print("inexistente:", corto(v.calificar(os.path.join(TMP, "x.json"))))
