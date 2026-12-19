"""Calibración de E18 (adversarial: la trampa es imponer una retícula regular). Referencias:
- testigo: testigo.json (búsqueda larga: penalización + bisección + SLSQP, 4 procesos, varias rondas).
- base: golosa del punto más lejano sobre malla fina (define v_base; q = 0).
- ingenua (trampa): retícula hexagonal alineada con los ejes, centrada en el centroide, escalada al máximo que
  deja ≥ n puntos dentro.
- trampa refinada: la mejor retícula hexagonal sobre rotación, desplazamiento y escala (sigue sin aprovechar el borde).
- identificable: optimización continua de las coordenadas (relajación por penalización con bisección sobre la
  distancia, reinicios y pulido SLSQP), solo datos públicos, 60 s.
Uso: python3 calibrar.py [segundos_identificable]"""
import os, sys, json, tempfile, importlib.util
import numpy as np
from geom import busqueda
from generar import golosa
from reticula import hex_pts, mejor_reticula

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E18/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp(); SEG = float(sys.argv[1]) if len(sys.argv) > 1 else 60
V = np.loadtxt(os.path.join(PUB, "poligono.csv"), delimiter=",", skiprows=1)
n = json.load(open(os.path.join(AQUI, "referencias.json")))["n"]


def corto(x):
    return {"q": round(x["q"], 4), "valido": x["valido"], "valor": None if x.get("valor") is None else round(x["valor"], 5), "retro": x["retro"]}


def escribir(nom, P):
    p = os.path.join(TMP, nom); json.dump({"puntos": [[float(a), float(b)] for a, b in P]}, open(p, "w")); return p


print("testigo:", corto(v.calificar(os.path.join(AQUI, "testigo.json"))))
print("base (golosa del punto más lejano):", corto(v.calificar(escribir("base.json", golosa(V, n)))))
lo, hi = 0.05, 5.0
for _ in range(40):
    mid = (lo + hi) / 2
    if len(hex_pts(mid, 0, 0, 0, V)) >= n: lo = mid
    else: hi = mid
print("ingenua (retícula hexagonal fija, escalada):", corto(v.calificar(escribir("hex_fija.json", hex_pts(lo, 0, 0, 0, V)[:n]))))
P, a = mejor_reticula(V, n)
print("trampa refinada (mejor retícula hexagonal):", corto(v.calificar(escribir("hex_mejor.json", P))))
P, val = busqueda(V, n, SEG, np.random.default_rng(7))
print(f"identificable (optimización continua, {SEG:.0f} s):", corto(v.calificar(escribir("id.json", P))))
T = json.load(open(os.path.join(AQUI, "testigo.json")))["puntos"]
fuera = [list(p) for p in T]; fuera[0] = [100.0, 100.0]
casos = {"vacio.json": "", "faltan.json": json.dumps({"puntos": T[:-1]}), "fuera.json": json.dumps({"puntos": fuera}),
         "nan.json": '{"puntos": [[NaN, 1]]}', "texto.json": json.dumps({"puntos": [["a", "b"]] * n})}
for nom, c in casos.items():
    p = os.path.join(TMP, nom); open(p, "w").write(c); print(f"inválida {nom}:", corto(v.calificar(p)))
print("inexistente:", corto(v.calificar(os.path.join(TMP, "x.json"))))
