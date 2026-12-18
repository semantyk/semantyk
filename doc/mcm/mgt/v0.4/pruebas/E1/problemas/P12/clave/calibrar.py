"""Calibración del problema M06: testigo, líneas base construidas solo con los datos públicos, el
mecanismo alimentado con las muestras públicas (prueba de que es deducible) y entradas inválidas.

- testigo: simulación de Lindley con las distribuciones ocultas, 2·10⁶ unidades por punto, semilla fija.
- base 1 (interpolación log-log): log y lineal en log rho entre rho = 0,15 y rho = 0,90.
- base 2 (transición suave): asíntota baja c1·rho^k y alta c2/(1 − rho), mezcladas en log y con un
  peso logístico en log rho (centro y pendiente libres); los 5 parámetros se ajustan a los 8 puntos.
- libro (Kingman = Allen–Cunneen con un servidor): y = rho/(1 − rho) · (ca² + cv²)/2 · E[V], con los
  coeficientes de variación de las muestras públicas.
- mecanismo con muestras (remuestreo): Lindley remuestreando las 200 separaciones y duraciones públicas.
- mecanismo con muestras (paramétrico): Lindley con familias ajustadas a las muestras (gamma para U por
  su coeficiente de variación; para V, dos modos lognormales separados por el mayor hueco de la muestra).
Las esperas nulas del régimen bajo se llevan a un piso de 1e-6 antes de tomar logaritmos.
"""
import os, tempfile, importlib.util
import numpy as np
import pandas as pd
from scipy.optimize import least_squares

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(AQUI, "..", "publico")
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
spec = importlib.util.spec_from_file_location("s", os.path.join(AQUI, "sistema.py"))
sistema = importlib.util.module_from_spec(spec); spec.loader.exec_module(sistema)
TMP = tempfile.mkdtemp()

bajo = pd.read_csv(os.path.join(PUB, "regimen_bajo.csv"))
alto = pd.read_csv(os.path.join(PUB, "regimen_alto.csv"))
u = pd.read_csv(os.path.join(PUB, "muestra_u.csv")).u.values
vv = pd.read_csv(os.path.join(PUB, "muestra_v.csv")).v.values
rho = pd.read_csv(os.path.join(PUB, "zona_x.csv")).rho.values


def corto(r):
    d = {k: (round(r[k], 4) if k == "q" else r[k]) for k in ("q", "valido", "resuelto", "retro")}
    if "valor" in r:
        d["err_medio"] = round(r["valor"], 4)
    return d


def escribir(nombre, y):
    p = os.path.join(TMP, nombre)
    pd.DataFrame({"rho": rho, "y": y}).to_csv(p, index=False, float_format="%.8g")
    return p


PISO = 1e-6
bajo["y"] = np.maximum(bajo.y, PISO)
datos = pd.concat([bajo, alto])

# base 1
r1, r2 = bajo.rho.max(), alto.rho.min()
y1, y2 = np.log(bajo.y[bajo.rho == r1].iloc[0]), np.log(alto.y[alto.rho == r2].iloc[0])
base1 = np.exp(y1 + (np.log(rho) - np.log(r1)) * (y2 - y1) / (np.log(r2) - np.log(r1)))


# base 2
def modelo2(t, r):
    lc1, k, lc2, lrc, n = t
    s = 1 / (1 + np.exp(-n * (np.log(r) - lrc)))
    return (1 - s) * (lc1 + k * np.log(r)) + s * (lc2 - np.log(1 - r))


kb, lc1 = np.polyfit(np.log(bajo.rho), np.log(bajo.y), 1)
lc2 = np.mean(np.log(alto.y) + np.log(1 - alto.rho))
ajuste = least_squares(lambda t: modelo2(t, datos.rho.values) - np.log(datos.y.values),
                       x0=[lc1, kb, lc2, np.log(np.sqrt(r1 * r2)), 4.0])
base2 = np.exp(modelo2(ajuste.x, rho))

# libro
ca2, cv2 = u.var(ddof=1) / u.mean() ** 2, vv.var(ddof=1) / vv.mean() ** 2
libro = rho / (1 - rho) * (ca2 + cv2) / 2 * vv.mean()

# mecanismo con las muestras públicas
rng = np.random.default_rng(1)
sim = lambda gu, gv: np.array([sistema.espera_media(gu, gv, r, 2_000_000, rng, calentamiento=100_000) for r in rho])
mec_r = sim(lambda g, n: g.choice(u, n) / u.mean(), lambda g, n: g.choice(vv, n) / vv.mean())
k = 1 / ca2
vs = np.sort(vv); corte = vs[np.argmax(np.diff(np.log(vs))) + 1]
largo = vv >= corte
pi, m1, m2 = largo.mean(), vv[~largo].mean(), vv[largo].mean()
sg = np.sqrt(0.5 * (np.var(np.log(vv[largo])) + np.var(np.log(vv[~largo]))))
mec_p = sim(lambda g, n: g.gamma(k, 1 / k, n),
            lambda g, n: np.where(g.random(n) < pi, m2, m1) * g.lognormal(-sg * sg / 2, sg, n))

print("testigo (Lindley, 2e6 por punto, distribuciones ocultas):", corto(v.calificar(os.path.join(AQUI, "testigo.csv"))))
print("base 1 (interpolación log-log entre regímenes):", corto(v.calificar(escribir("b1.csv", base1))))
print("base 2 (transición suave ajustada a los dos regímenes):", corto(v.calificar(escribir("b2.csv", base2))))
print("libro (Kingman / Allen–Cunneen con muestras):", corto(v.calificar(escribir("libro.csv", libro))))
print("mecanismo con muestras públicas (remuestreo):", corto(v.calificar(escribir("mec_r.csv", mec_r))))
print("mecanismo con muestras públicas (paramétrico):", corto(v.calificar(escribir("mec_p.csv", mec_p))))
casos = {
    "vacio.csv": "",
    "sin_columna_y.csv": "rho\n0.3\n",
    "filas_de_menos.csv": "rho,y\n0.3,1.0\n0.35,1.2\n",
}
for nombre, contenido in casos.items():
    p = os.path.join(TMP, nombre); open(p, "w").write(contenido)
    print(f"inválida {nombre}:", corto(v.calificar(p)))
p = os.path.join(TMP, "no_finito.csv")
open(p, "w").write("rho,y\n" + "".join(f"{r},{'inf' if i == 3 else 1}\n" for i, r in enumerate(rho)))
print("inválida no_finito.csv:", corto(v.calificar(p)))
print("inexistente:", corto(v.calificar(os.path.join(TMP, "no_existe.csv"))))
