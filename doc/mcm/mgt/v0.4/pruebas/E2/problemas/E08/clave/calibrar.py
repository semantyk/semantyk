"""Calibración del problema E08. Uso: python3 calibrar.py [--semillas N]

- testigo (oráculo): mecanismo verdadero con sus parámetros (testigo.json).
- familia verdadera ajustada: y = a x + c x^(1+m) + b x² con m libre, ajustada solo a lo público.
- identificable: enfoque genérico de combinación de asintotas, y = [(a x)^p + (b x²)^p]^(1/p) con p
  libre (p = 1 sería el consenso); no conoce el término intermedio. Las correcciones visibles en ambos
  regímenes obligan a p ≈ 0,6 y rechazan la suma.
- ingenua: el consenso del enunciado (a del régimen lento, b del rápido, sumar).
- suma ajustada a todo: a x + b x² por mínimos cuadrados relativos en ambos regímenes.
Con --semillas N repite las referencias en N instancias nuevas para comprobar que la escala de q es del
diseño y no de esta instancia.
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
from scipy.optimize import least_squares


def leer_pub():
    L = pd.read_csv(os.path.join(G.PUB, "lento.csv")); R = pd.read_csv(os.path.join(G.PUB, "rapido.csv"))
    Z = pd.read_csv(os.path.join(G.PUB, "zona_x.csv"), dtype=str)
    return {"lento": (L.x.values, L.y.values), "rapido": (R.x.values, R.y.values), "zona": Z.x.astype(float).values}


def referencias(pub):
    xl, yl = pub["lento"]; xr, yr = pub["rapido"]; xz = pub["zona"]
    x = np.r_[xl, xr]; y = np.r_[yl, yr]
    a1 = np.exp(np.mean(np.log(yl / xl))); b1 = np.exp(np.mean(np.log(yr / xr ** 2)))
    out = {}
    out["ingenua (consenso: sumar las leyes límite)"] = (a1 * xz + b1 * xz ** 2, 0.03 * (a1 * xz + b1 * xz ** 2))
    q = least_squares(lambda p: (np.exp(p[0]) * x + np.exp(p[1]) * x ** 2 - y) / y, [np.log(a1), np.log(b1)]).x
    yj = np.exp(q[0]) * xz + np.exp(q[1]) * xz ** 2
    out["suma ajustada a ambos regímenes"] = (yj, 0.03 * yj)

    def cu(p, v):
        P = np.exp(p[2]); return ((np.exp(p[0]) * v) ** P + (np.exp(p[1]) * v ** 2) ** P) ** (1 / P)
    q = least_squares(lambda p: (cu(p, x) - y) / y, [np.log(a1), np.log(b1), 0.0]).x
    yc = cu(q, xz)
    out["identificable (asintotas con exponente libre)"] = (yc, 0.04 * yc)

    def t3(p, v):
        return np.exp(p[0]) * v + np.exp(p[2]) * v ** (1 + p[3]) + np.exp(p[1]) * v ** 2
    xs = a1 / b1; best = None
    for m0 in (0.3, 0.5, 0.7, 0.9):
        r = least_squares(lambda p: (t3(p, x) - y) / y, [np.log(a1), np.log(b1), np.log(a1 * xs ** -m0), m0],
                          bounds=([-50, -50, -50, 0.05], [50, 50, 50, 0.98]))
        if best is None or r.cost < best.cost:
            best = r
    yt = t3(best.x, xz)
    out["familia verdadera ajustada (m libre)"] = (yt, 0.01 * yt)
    return out


if __name__ == "__main__":
    correr(leer_pub, referencias, ["familia verdadera ajustada (m libre)", "identificable (asintotas con exponente libre)",
                                   "ingenua (consenso: sumar las leyes límite)", "suma ajustada a ambos regímenes"], n_semillas())
