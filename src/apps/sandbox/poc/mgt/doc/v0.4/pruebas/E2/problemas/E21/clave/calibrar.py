"""Calibración de E21. Referencias:
- testigo: la imagen verdadera.
- identificable: MILP con proyecciones exactas que minimiza el perímetro (pares 4-vecinos distintos); usa
  solo los datos públicos y la idea de que objetos convexos y separados tienen frontera corta.
- ingenua: retroproyección (promedio de las tres sumas que pasan por cada píxel) y umbral que enciende
  tantos píxeles como la suma total.
- extra: imagen consistente cualquiera (MILP sin objetivo) y LP relajado redondeado.
Más 3+ entradas inválidas."""
import os, sys, json, tempfile, importlib.util
import numpy as np, pandas as pd
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import tomo
from scipy.optimize import linprog
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E21/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp()
f = pd.read_csv(os.path.join(PUB, "filas.csv")).suma.values
c = pd.read_csv(os.path.join(PUB, "columnas.csv")).suma.values
d = pd.read_csv(os.path.join(PUB, "diagonales.csv")).suma.values
N = len(f); meds = [f, c, d]


def esc(nombre, img):
    p = os.path.join(TMP, nombre)
    json.dump({"imagen": ["".join("1" if x else "0" for x in fila) for fila in img], "nota": "calibración"}, open(p, "w"))
    return p


def corto(r):
    return {k: (round(r[k], 4) if isinstance(r.get(k), float) else r.get(k)) for k in ("q", "valido", "valor", "retro") if k in r}


filas = []
filas.append(("testigo", v.calificar(os.path.join(AQUI, "testigo.json"))))
filas.append(("identificable (MILP mín. perímetro)", v.calificar(esc("id.json", tomo.min_perimetro(meds, N, limite=170)))))
filas.append(("ingenua (retroproyección + umbral)", v.calificar(esc("bp.json", tomo.retroproyeccion(meds, N)))))
# LP relajado sin regularizar, redondeado al número de píxeles
Ls = tomo.etiquetas(N)
A = np.vstack([np.eye(m)[L].T for L, m in zip(Ls, (N, N, 2 * N - 1))])
lp = linprog(np.zeros(N * N), A_eq=A, b_eq=np.r_[f, c, d], bounds=(0, 1), method="highs").x
thr = np.sort(lp)[::-1][int(f.sum()) - 1]
filas.append(("extra: LP relajado redondeado", v.calificar(esc("lp.json", (lp >= thr).reshape(N, N)))))
filas.append(("extra: imagen vacía", v.calificar(esc("vacia.json", np.zeros((N, N), bool)))))
print("| referencia | q | e | válido |\n|---|---|---|---|")
for n, r in filas:
    print(f"| {n} | {r['q']:.3f} | {r.get('valor', float('nan')):.3f} | {r['valido']} |")
casos = {"vacio.json": "", "no_json.json": "0101\n", "sin_nota.json": json.dumps({"imagen": ["0" * N] * N}),
         "tamano_mal.json": json.dumps({"imagen": ["0" * N] * (N - 1), "nota": "x"}),
         "caracteres_mal.json": json.dumps({"imagen": ["2" * N] * N, "nota": "x"})}
for nombre, cont in casos.items():
    p = os.path.join(TMP, nombre); open(p, "w").write(cont)
    print(f"inválida {nombre}:", corto(v.calificar(p)))
print("inexistente:", corto(v.calificar(os.path.join(TMP, "no_existe.json"))))
