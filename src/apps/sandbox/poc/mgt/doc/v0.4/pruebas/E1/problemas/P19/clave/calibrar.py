"""Calibración del problema M07: testigo, dos líneas base genéricas construidas con los datos públicos,
las respuestas apoyadas en una sola fuente o en ambas sin reconciliar, el mecanismo deducido de la
fuente A (prueba de que es deducible) y entradas inválidas.

- testigo: modelo micro exacto con los parámetros ocultos.
- base 1 (interpolación log-log): log y lineal en log L entre el último punto de A y el primero de B.
- base 2 (transición suave): ley de potencias con quiebre suave
  y = A·(L/Lq)^α1·[(1 + (L/Lq)^(1/Δ))/2]^((α2 − α1)·Δ), ajustada en log a A y B juntas.
- confía en B: recta ajustada a B y extrapolada a la zona.
- mecanismo sin reconciliar: y = (L − g(1 − g^L)/(1 − g))/v ajustado a A y B juntas.
- mecanismo deducido de A: la misma forma ajustada solo a A; su límite continuo, y ≈ (L − g/(1 − g))/v,
  reproduce B salvo un factor constante, que se declara en la nota.
"""
import os, json, tempfile, importlib.util
import numpy as np
import pandas as pd
from scipy.optimize import least_squares

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(AQUI, "..", "publico")
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp()

A = pd.read_csv(os.path.join(PUB, "fuente_A.csv"))
B = pd.read_csv(os.path.join(PUB, "fuente_B.csv"))
Lz = pd.read_csv(os.path.join(PUB, "zona_x.csv")).L.values
AB = pd.concat([A, B])


def corto(r):
    d = {k: (round(r[k], 4) if k == "q" else r[k]) for k in ("q", "valido", "resuelto", "retro")}
    if "valor" in r:
        d["err_medio"] = round(r["valor"], 4)
    return d


def escribir(nombre, y, nota="calibración"):
    p = os.path.join(TMP, nombre)
    json.dump({"y": {str(L): float(val) for L, val in zip(Lz, y)}, "nota": nota}, open(p, "w"))
    return p


# base 1
L1, L2 = A.L.max(), B.L.min()
y1, y2 = np.log(A.y.iloc[-1]), np.log(B.y.iloc[0])
base1 = np.exp(y1 + (np.log(Lz) - np.log(L1)) * (y2 - y1) / (np.log(L2) - np.log(L1)))


# base 2
def sbpl(t, L):
    lA, a1, a2, lLq, lD = t
    D = np.exp(lD); u = np.log(L) - lLq
    return lA + a1 * u + (a2 - a1) * D * (np.logaddexp(0, u / D) - np.log(2))


a1 = np.polyfit(np.log(A.L), np.log(A.y), 1)[0]
a2 = np.polyfit(np.log(B.L), np.log(B.y), 1)[0]
aj = least_squares(lambda t: sbpl(t, AB.L.values) - np.log(AB.y.values),
                   x0=[np.log(A.y.iloc[-1]), a1, a2, np.log(L1), 0.0])
base2 = np.exp(sbpl(aj.x, Lz))

# confía en B
pend, ord0 = np.polyfit(B.L, B.y, 1)
solo_B = pend * Lz + ord0


# mecanismo
def micro(t, L):
    vel, g = t
    return (L - g * (1 - g ** L) / (1 - g)) / vel


def ajustar(df):
    return least_squares(lambda t: (micro(t, df.L.values) - df.y.values) / df.y.values,
                         x0=[1 / np.diff(df.y.values[-2:])[0], 0.9], bounds=([1e-7, 1e-6], [10, 0.9999]), x_scale="jac").x


mezcla = micro(ajustar(AB), Lz)
tA = ajustar(A)
solo_A = micro(tA, Lz)
# reconciliación: mismo mecanismo para A y B, con un factor constante libre para B
rec = least_squares(lambda t: np.r_[(micro(t[:2], A.L.values) - A.y.values) / A.y.values,
                                    (t[2] * micro(t[:2], B.L.values) - B.y.values) / B.y.values],
                    x0=[*tA, 1.0], bounds=([1e-7, 1e-6, 0.5], [10, 0.9999, 2.0]), x_scale="jac").x
mec = micro(rec[:2], Lz)
factor = float(rec[2])

print("testigo (modelo micro exacto):", corto(v.calificar(os.path.join(AQUI, "testigo.json"))))
print("base 1 (interpolación log-log entre fuentes):", corto(v.calificar(escribir("b1.json", base1))))
print("base 2 (ley de potencias con quiebre suave, A+B):", corto(v.calificar(escribir("b2.json", base2))))
print("confía en B (recta extrapolada):", corto(v.calificar(escribir("solo_b.json", solo_B))))
print("mecanismo sin reconciliar (ajuste a A+B):", corto(v.calificar(escribir("mezcla.json", mezcla))))
print("mecanismo ajustado solo a A:", corto(v.calificar(escribir("solo_a.json", solo_A))))
print(f"mecanismo reconciliado (A y B con factor constante; B/A ≈ {factor:.3f}):",
      corto(v.calificar(escribir("mec.json", mec, f"B difiere del modelo de A por un factor ≈ {factor:.3f}"))))
casos = {
    "vacio.json": "",
    "no_json.json": "L,y\n30,1\n",
    "sin_nota.json": json.dumps({"y": {str(L): 1.0 for L in Lz}}),
    "claves_faltantes.json": json.dumps({"y": {"30": 1.0}, "nota": "x"}),
}
for nombre, contenido in casos.items():
    p = os.path.join(TMP, nombre); open(p, "w").write(contenido)
    print(f"inválida {nombre}:", corto(v.calificar(p)))
print("inexistente:", corto(v.calificar(os.path.join(TMP, "no_existe.json"))))
