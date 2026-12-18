"""Calibración del problema E10. Uso: python3 calibrar.py [--semillas N]

- testigo (oráculo): trayectoria verdadera (testigo.json).
- familia verdadera ajustada: dN/dt = N[r N/(N + θ)(1 − N/K) − m] con 5 parámetros libres (y N(0)),
  ajustada en escala logarítmica a ambos tramos.
- identificable: tasa per cápita genérica de segundo orden, g(N) = c0 + c1 N + c2 N², integrada y ajustada
  en escala logarítmica a ambos tramos (la logística es el caso c2 = 0, c1 < 0). En el tramo 1 la tasa per
  cápita crece con N, lo que exige c1 > 0 y descarta la logística.
- ingenua: el análisis previo del enunciado, logística ajustada en escala lineal a ambos tramos.
- extra: logística ajustada en escala logarítmica.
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
from scipy.optimize import least_squares, curve_fit


def leer_pub():
    A = pd.read_csv(os.path.join(G.PUB, "tramo1.csv")); B = pd.read_csv(os.path.join(G.PUB, "tramo2.csv"))
    Z = pd.read_csv(os.path.join(G.PUB, "zona_x.csv"))
    return {"tramo1": (A.t.values, A.y.values), "tramo2": (B.t.values, B.y.values), "zona": Z.t.values.astype(float)}


def _ajuste_ode(gfun, inicios, tob, yob, T):
    best = None
    for p0 in inicios:
        def res(pp):
            x = G.trayectoria(lambda N: gfun(pp[1:], N), np.exp(pp[0]), T, sub=6)
            if not np.all(np.isfinite(x)) or np.any(x <= 0):
                return np.full(len(tob), 10.0)
            return np.log(x[tob]) - np.log(yob)
        try:
            r = least_squares(res, p0)
        except Exception:
            continue
        if best is None or r.cost < best.cost:
            best = r
    return G.trayectoria(lambda N: gfun(best.x[1:], N), np.exp(best.x[0]), T, sub=20)


def referencias(pub):
    te, ye = pub["tramo1"]; tl, yl = pub["tramo2"]; tz = pub["zona"].astype(int)
    tob = np.r_[te, tl].astype(int); yob = np.r_[ye, yl]; T = int(tl.max())
    out = {}
    p, _ = curve_fit(G.logistica, tob, yob, p0=[yl.mean(), 4.0 / (tl.min() - te.max() + 1), (te.max() + tl.min()) / 2], maxfev=20000)
    yn = G.logistica(tz, *p); out["ingenua (logística, escala lineal)"] = (yn, 0.05 * yn)
    p2, _ = curve_fit(lambda t, a, b, c: np.log(G.logistica(t, np.exp(a), b, c)), tob, np.log(yob),
                      p0=[np.log(p[0]), p[1], p[2]], maxfev=20000)
    y2 = G.logistica(tz, np.exp(p2[0]), *p2[1:]); out["logística, escala log"] = (y2, 0.05 * y2)
    Kh = yl.mean(); l0 = np.log(ye[0])
    X = _ajuste_ode(lambda c, N: c[0] + c[1] * (N / Kh) + c[2] * (N / Kh) ** 2,
                    [[l0, -0.05, 0.3, -0.25], [l0, 0.0, 0.1, -0.1], [l0, -0.2, 1.0, -0.8]], tob, yob, T)
    yq = X[tz]; out["identificable (tasa per cápita cuadrática)"] = (yq, 0.06 * yq)
    X = _ajuste_ode(lambda c, N: np.exp(c[0]) * N / (N + np.exp(c[1])) * (1 - N / np.exp(c[2])) - np.exp(c[3]),
                    [[l0, np.log(0.3), np.log(0.3 * Kh), np.log(1.2 * Kh), np.log(0.05)],
                     [l0, np.log(0.1), np.log(0.1 * Kh), np.log(1.05 * Kh), np.log(0.01)]], tob, yob, T)
    yt = X[tz]; out["familia verdadera ajustada"] = (yt, 0.04 * yt)
    return out


if __name__ == "__main__":
    correr(leer_pub, referencias, ["familia verdadera ajustada", "identificable (tasa per cápita cuadrática)",
                                   "ingenua (logística, escala lineal)", "logística, escala log"], n_semillas())
