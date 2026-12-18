"""Calibración del problema E07. Uso: python3 calibrar.py [--semillas N]

- testigo (oráculo): serie de modos verdadera con sus parámetros (testigo.json).
- identificable: difusión con intercambio en la frontera, probando las tres geometrías estándar (placa,
  cilindro, esfera) con (Bi, τ, A) libres, y eligiendo la de menor residuo. El √t de los tiempos cortos
  delata la difusión; la geometría se elige por el ajuste, sin conocerla.
- espectral sin modelo: y = Σ w_k exp(−k t), w_k ≥ 0 en una malla logarítmica de tasas (función
  completamente monótona, NNLS con suavizado); no supone geometría ni ley alguna.
- ingenua: ley de enfriamiento de un solo exponencial ajustada a los tiempos largos y extrapolada.
- extra: interpolación log y – log t entre el último dato corto y el primero largo.
"""
# --- arnés común de calibración (incluido en cada calibrar.py) ---
import os, sys, json, tempfile, importlib.util
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))


def _cargar(nombre):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(AQUI, nombre + ".py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


V = _cargar("verificar")
G = _cargar("generar")
TMP = tempfile.mkdtemp()


def _escribir(nombre, xs, y, sd, nota="calibración"):
    p = os.path.join(TMP, nombre)
    json.dump({"y": {f"{x:.6g}": float(v) for x, v in zip(xs, y)},
               "sd": {f"{x:.6g}": float(max(s, 1e-12)) for x, s in zip(xs, sd)}, "nota": nota}, open(p, "w"))
    return p


def _corto(r):
    d = {"q": round(r["q"], 4), "valido": r["valido"], "resuelto": r["resuelto"], "retro": r["retro"]}
    if r.get("valor") is not None:
        d["err"] = round(r["valor"], 4); d["crps"] = round(r["detalle"]["crps"], 4)
    return d


def correr(leer_pub, referencias, orden, n_sem=0, base_sem=1000):
    pub = leer_pub()
    xs = pub["zona"]
    print(f"{'referencia':44s} q       err     crps")
    r = V.calificar(os.path.join(AQUI, "testigo.json"))
    print(f"{'testigo (oráculo: mecanismo y parámetros ocultos)':44s} {r['q']:.4f}  {r['valor']:.4f}  {r['detalle']['crps']:.4f}")
    refs = referencias(pub)
    for k in orden:
        y, sd = refs[k]
        r = V.calificar(_escribir(k.split()[0] + ".json", xs, y, sd))
        print(f"{k:44s} {r['q']:.4f}  {r['valor']:.4f}  {r['detalle']['crps']:.4f}")
    casos = {"vacio.json": "", "no_json.json": "x,y\n1,2\n",
             "sin_sd.json": json.dumps({"y": {f"{x:.6g}": 1.0 for x in xs}, "nota": "x"}),
             "sd_negativa.json": json.dumps({"y": {f"{x:.6g}": 1.0 for x in xs}, "sd": {f"{x:.6g}": -1.0 for x in xs}, "nota": "x"}),
             "claves_faltantes.json": json.dumps({"y": {f"{xs[0]:.6g}": 1.0}, "sd": {f"{xs[0]:.6g}": 1.0}, "nota": "x"})}
    for nombre, contenido in casos.items():
        p = os.path.join(TMP, nombre); open(p, "w").write(contenido)
        print(f"inválida {nombre}:", _corto(V.calificar(p)))
    print("inexistente:", _corto(V.calificar(os.path.join(TMP, "no_existe.json"))))
    if n_sem:
        print(f"\nRobustez del diseño: {n_sem} semillas alternativas (instancias en memoria, misma métrica)")
        tabla = {k: [] for k in orden}
        for i in range(n_sem):
            inst = G.construir(base_sem + i)
            rf = referencias(inst["pub"])
            for k in orden:
                y, sd = rf[k]
                q, eb, _ = V.puntuar(list(map(float, y)), list(map(float, np.maximum(sd, 1e-12))), list(map(float, inst["real"])))
                tabla[k].append(q)
        for k in orden:
            a = np.array(tabla[k])
            print(f"  {k:44s} min {a.min():.3f}  mediana {np.median(a):.3f}  max {a.max():.3f}")


def n_semillas():
    if "--semillas" in sys.argv:
        return int(sys.argv[sys.argv.index("--semillas") + 1])
    return 0
# --- fin del arnés ---
import pandas as pd
from scipy.optimize import least_squares, nnls


def leer_pub():
    C = pd.read_csv(os.path.join(G.PUB, "corto.csv")); L = pd.read_csv(os.path.join(G.PUB, "largo.csv"))
    Z = pd.read_csv(os.path.join(G.PUB, "zona_x.csv"), dtype=str)
    return {"corto": (C.t.values, C.y.values), "largo": (L.t.values, L.y.values), "zona": Z.t.astype(float).values}


def referencias(pub):
    tc, yc = pub["corto"]; tl, yl = pub["largo"]; tz = pub["zona"]
    t = np.r_[tc, tl]; y = np.r_[yc, yl]
    out = {}
    p = np.polyfit(tl, np.log(yl), 1); yn = np.exp(np.polyval(p, tz))
    out["ingenua (un exponencial ajustado a t largos)"] = (yn, 0.1 * yn)
    yi = np.exp(np.interp(np.log(tz), np.log([tc.max(), tl.min()]), np.log([yc[np.argmax(tc)], yl[np.argmin(tl)]])))
    out["interpolación log-log entre regímenes"] = (yi, 0.1 * yi)
    ks = np.geomspace(0.01 / tl.max(), 10 / tc.min(), 140)
    M = np.exp(-np.outer(t, ks)) / y[:, None]; D = 1e-3 * np.diff(np.eye(len(ks)), 2, axis=0)
    w, _ = nnls(np.r_[M, D], np.r_[np.ones(len(t)), np.zeros(D.shape[0])], maxiter=20000)
    ye = np.exp(-np.outer(tz, ks)) @ w
    out["espectral sin modelo (completamente monótona)"] = (ye, 0.03 * ye)
    best = None
    k1 = -np.polyfit(tl, np.log(yl), 1)[0]
    for geo in G.GEOS:
        for b0 in (0.5, 1.5, 4.0):
            l1 = G.autovalores(geo, b0, 1)[0]
            r = least_squares(lambda q: (np.exp(q[2]) * G.superficie(geo, np.exp(q[0]), t / np.exp(q[1]), 120) - y) / y,
                              [np.log(b0), np.log(l1 ** 2 / k1), np.log(yc[0])], bounds=([-5, -20, -20], [5, 30, 30]))
            if best is None or r.cost < best[1].cost:
                best = (geo, r)
    geo, r = best
    yg = np.exp(r.x[2]) * G.superficie(geo, np.exp(r.x[0]), tz / np.exp(r.x[1]), 400)
    out["identificable (difusión, mejor de 3 geometrías)"] = (yg, 0.005 * yg)
    return out


if __name__ == "__main__":
    correr(leer_pub, referencias, ["identificable (difusión, mejor de 3 geometrías)", "espectral sin modelo (completamente monótona)",
                                   "ingenua (un exponencial ajustado a t largos)", "interpolación log-log entre regímenes"], n_semillas())
