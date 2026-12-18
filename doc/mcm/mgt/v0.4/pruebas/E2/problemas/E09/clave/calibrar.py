"""Calibración del problema E09. Uso: python3 calibrar.py [--semillas N]

- testigo (oráculo): mecanismo verdadero con sus parámetros (testigo.json).
- familia verdadera ajustada: V x/(K + x)/(1 + (x/Ki)^n) con n libre, ajustada solo a lo público.
- identificable: forma de "resistencias en serie" genérica 1/y = A/x + B + C·x^n con n libre (la pendiente
  del régimen alto, ≈ −n, se lee directamente; B se apoya en la curvatura de ambos regímenes).
- ingenua: el modelo estándar de inhibición por sustrato (n = 1), y = V x/(K + x + x²/Ki), ajustado a todo.
- extra: recta log-log entre el último punto bajo y el primero alto; parábola en log-log.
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
    B = pd.read_csv(os.path.join(G.PUB, "bajo.csv")); A = pd.read_csv(os.path.join(G.PUB, "alto.csv"))
    Z = pd.read_csv(os.path.join(G.PUB, "zona_x.csv"), dtype=str)
    return {"bajo": (B.x.values, B.y.values), "alto": (A.x.values, A.y.values), "zona": Z.x.astype(float).values}


def _mejor(fun, x, y, inicios, **kw):
    best = None
    for p0 in inicios:
        try:
            r = least_squares(lambda p: (fun(p, x) - y) / y, p0, **kw)
        except Exception:
            continue
        if np.isfinite(r.cost) and (best is None or r.cost < best.cost):
            best = r
    return best.x


def referencias(pub):
    xb, yb = pub["bajo"]; xa, ya = pub["alto"]; xz = pub["zona"]
    x = np.r_[xb, xa]; y = np.r_[yb, ya]
    s_b = np.mean(yb / xb); xm = np.sqrt(xb.max() * xa.min()); ym = max(yb.max(), ya.max())
    out = {}
    hal = lambda p, v: np.exp(p[0]) * v / (np.exp(p[1]) + v + v ** 2 / np.exp(p[2]))
    p = _mejor(hal, x, y, [[np.log(ym * k), np.log(ym * k / s_b), np.log(xm * j)] for k in (1, 3, 10) for j in (0.3, 1, 3)])
    yh = hal(p, xz); out["ingenua (inhibición estándar n = 1)"] = (yh, 0.05 * yh)
    gh = lambda p, v: 1 / (np.exp(p[0]) / v + np.exp(p[1]) + np.exp(p[2]) * v ** p[3])
    n_a = -np.polyfit(np.log(xa), np.log(ya), 1)[0]
    p = _mejor(gh, x, y, [[np.log(1 / s_b), np.log(1 / ym / k), np.log(np.mean(1 / (ya * xa ** n0))), n0]
                          for n0 in (n_a, 1.0, 2.0, 3.0) for k in (1, 3)],
               bounds=([-60, -60, -80, 0.2], [60, 60, 80, 6]))
    yg = gh(p, xz); out["identificable (1/y = A/x + B + C x^n)"] = (yg, 0.04 * yg)
    tf = lambda p, v: np.exp(p[0]) * v / (np.exp(p[1]) + v) / (1 + (v / np.exp(p[2])) ** p[3])
    p = _mejor(tf, x, y, [[np.log(ym * k), np.log(xm * j), np.log(xm), n0] for k in (1, 3) for j in (0.3, 1, 3) for n0 in (n_a, 2.0)],
               bounds=([-60, -60, -60, 0.2], [60, 60, 60, 6]))
    yt = tf(p, xz); out["familia verdadera ajustada (n libre)"] = (yt, 0.02 * yt)
    ch = np.exp(np.interp(np.log(xz), np.log([xb.max(), xa.min()]), np.log([yb[np.argmax(xb)], ya[np.argmin(xa)]])))
    out["recta log-log entre regímenes"] = (ch, 0.3 * ch)
    pq = np.polyfit(np.log(x), np.log(y), 2); yq = np.exp(np.polyval(pq, np.log(xz)))
    out["parábola log-log"] = (yq, 0.2 * yq)
    return out


if __name__ == "__main__":
    correr(leer_pub, referencias, ["familia verdadera ajustada (n libre)", "identificable (1/y = A/x + B + C x^n)",
                                   "ingenua (inhibición estándar n = 1)", "parábola log-log", "recta log-log entre regímenes"], n_semillas())
