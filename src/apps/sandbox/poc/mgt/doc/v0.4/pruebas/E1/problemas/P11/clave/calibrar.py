"""Calibración del problema M05: testigo, dos líneas base genéricas construidas solo con los datos
públicos, el mecanismo ajustado a los datos públicos (prueba de que es deducible) y entradas inválidas.

- testigo: integral de Fresnel paraxial exacta con los parámetros ocultos.
- base 1 (interpolación log-log): para cada x, log y se interpola linealmente en log p entre el perfil
  medido de p más alto del régimen bajo y el de p más bajo del régimen alto.
- base 2 (transición suave): rectángulo ajustado al régimen bajo y forma A/p·sinc²(B·x/p) ajustada al
  régimen alto, mezclados con peso w = 1/(1+(p/p_c)²), p_c = media geométrica del hueco entre regímenes.
- mecanismo ajustado: modelo de Fresnel con (a, lam) ajustados por mínimos cuadrados a los datos públicos.
"""
import os, tempfile, importlib.util
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit, least_squares
from scipy.special import fresnel

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(AQUI, "..", "publico")
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp()

bajo = pd.read_csv(os.path.join(PUB, "regimen_bajo.csv"))
alto = pd.read_csv(os.path.join(PUB, "regimen_alto.csv"))
zona = pd.read_csv(os.path.join(PUB, "zona_x.csv"))


def corto(r):
    d = {k: (round(r[k], 4) if k == "q" else r[k]) for k in ("q", "valido", "resuelto", "retro")}
    if "valor" in r:
        d["err_medio"] = round(r["valor"], 4)
    return d


def escribir(nombre, y):
    p = os.path.join(TMP, nombre)
    pd.DataFrame({"p": zona.p, "x": zona.x, "y": y}).to_csv(p, index=False, float_format="%.8g")
    return p


# base 1
pb, pa = bajo.p.max(), alto.p.min()
gb, ga = bajo[bajo.p == pb], alto[alto.p == pa]
piso = 1e-6
yb = np.interp(zona.x, gb.x, np.maximum(gb.y, piso), left=piso, right=piso)
ya = np.interp(zona.x, ga.x, np.maximum(ga.y, piso), left=piso, right=piso)
s = (np.log(zona.p) - np.log(pb)) / (np.log(pa) - np.log(pb))
base1 = np.exp((1 - s) * np.log(yb) + s * np.log(ya))

# base 2
h = np.median(bajo.y[np.abs(bajo.x) < 0.2 * bajo.x.abs().max()])
anchos = [2 * np.abs(g.x[g.y > h / 2]).max() for _, g in bajo.groupby("p")]
ancho = float(np.mean(anchos))
rect = lambda x: h * (np.abs(x) < ancho / 2)
g0 = alto[alto.p == alto.p.min()]
A0 = g0.y.max() * g0.p.iloc[0]
x1 = np.abs(g0.x[(g0.y < 0.05 * g0.y.max()) & (np.abs(g0.x) > 0)]).min()
B0 = g0.p.iloc[0] / x1
(A, B), _ = curve_fit(lambda X, A, B: A / X[0] * np.sinc(B * X[1] / X[0]) ** 2,
                      np.vstack([alto.p, alto.x]), alto.y, p0=[A0, B0])
lejos = lambda p, x: A / p * np.sinc(B * x / p) ** 2
pc = np.sqrt(pb * pa)
w = 1 / (1 + (zona.p / pc) ** 2)
base2 = w * rect(zona.x) + (1 - w) * lejos(zona.p, zona.x)


# mecanismo ajustado a los datos públicos
def fres(x, p, a, lam):
    k = np.sqrt(2 / (lam * p)); s1, c1 = fresnel(k * (-a / 2 - x)); s2, c2 = fresnel(k * (a / 2 - x))
    return 0.5 * ((c2 - c1) ** 2 + (s2 - s1) ** 2)


todo = pd.concat([bajo, alto])
peso = 1 / (0.01 * np.abs(todo.y) + 0.003 * todo.groupby("p").y.transform("max"))
r = least_squares(lambda t: (fres(todo.x.values, todo.p.values, t[0], t[1]) - todo.y.values) * peso.values,
                  x0=[ancho, ancho / B], x_scale=[ancho, ancho / B])
mec = fres(zona.x.values, zona.p.values, *r.x)

print("testigo (Fresnel exacto, parámetros ocultos):", corto(v.calificar(os.path.join(AQUI, "testigo.csv"))))
print("base 1 (interpolación log-log entre regímenes):", corto(v.calificar(escribir("b1.csv", base1))))
print("base 2 (transición suave rectángulo -> sinc² ajustados):", corto(v.calificar(escribir("b2.csv", base2))))
print("referencia (rectángulo del régimen bajo, define q=0):", corto(v.calificar(escribir("b0.csv", rect(zona.x)))))
print("mecanismo ajustado a datos públicos:", corto(v.calificar(escribir("mec.csv", mec))))
casos = {
    "vacio.csv": "",
    "sin_columna_y.csv": "p,x\n1,2\n",
    "mal_formado.csv": "p,x,y\n" + "".join(f"{a:.6g},{b:.6g},{'abc' if i == 7 else 1}\n"
                                          for i, (a, b) in enumerate(zip(zona.p, zona.x))),
}
for nombre, contenido in casos.items():
    p = os.path.join(TMP, nombre); open(p, "w").write(contenido)
    print(f"inválida {nombre}:", corto(v.calificar(p)))
fz = zona.copy(); fz["y"] = 1.0; fz.loc[0, "x"] = 12345.0
p = os.path.join(TMP, "x_ajeno.csv"); fz.to_csv(p, index=False)
print("inválida x_ajeno.csv:", corto(v.calificar(p)))
print("inexistente:", corto(v.calificar(os.path.join(TMP, "no_existe.csv"))))
