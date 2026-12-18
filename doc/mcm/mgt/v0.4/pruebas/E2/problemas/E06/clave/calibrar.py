"""Calibración del problema E06. Uso: python3 calibrar.py [--semillas N]

- testigo (oráculo): SEIR con los parámetros ocultos (testigo.json).
- identificable (constructivo, sin suponer la familia): de lo público salen tres números casi sin modelo:
  γ (regresión y(t) − y(t−1) = nuevos(t) − γ·ȳ), r (pendiente de log y en la fase de crecimiento) y R0
  (ecuación de tamaño final z = 1 − exp(−R0 z), válida para cualquier distribución de tiempos en mezcla
  homogénea). Un SIR exige R0 = 1 + r/γ; si el R0 del tamaño final es mayor, falta una demora entre
  contagio y caso activo: se añade una etapa con σ tal que (1 + r/σ)(1 + r/γ) = R0, y solo se ajusta el
  tamaño de la semilla inicial a los activos tempranos.
- familia verdadera ajustada: SEIR con (γ, σ, E0) libres y R0 del tamaño final, ajustado a activos y nuevos.
- ingenua: el SIR de manual ajustado a todo lo público (activos, nuevos y tamaño final a la vez).
- extra: SIR con R0 del tamaño final y γ = r/(R0 − 1) (sin usar los nuevos).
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
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares, brentq


def leer_pub():
    T = pd.read_csv(os.path.join(G.PUB, "temprana.csv")); F = pd.read_csv(os.path.join(G.PUB, "tamano_final.csv"))
    Z = pd.read_csv(os.path.join(G.PUB, "zona_x.csv"))
    return {"N": int(F.N[0]), "Z": float(F.total_final[0]), "temprana": (T.t.values, T.activos.values, T.nuevos.values),
            "zona": Z.t.values.astype(float)}


def sir(beta, gam, N, I0, tmax):
    f = lambda t, u: [-beta * u[0] * u[1] / N, beta * u[0] * u[1] / N - gam * u[1], beta * u[0] * u[1] / N]
    s = solve_ivp(f, (0, tmax), [N - I0, I0, 0.0], t_eval=np.arange(0, tmax + 1.0), rtol=1e-7, atol=1e-6, method="LSODA")
    if s.y.shape[1] != tmax + 1:
        return np.full(tmax + 1, 1e9), np.full(tmax + 1, 1e9), np.full(tmax + 1, 0.0)
    return s.y[1], np.diff(np.r_[0.0, s.y[2]]), s.y[0]


def referencias(pub):
    N, Z = pub["N"], pub["Z"]; td, ya, yn = pub["temprana"]; tz = pub["zona"].astype(int)
    tmax = int(tz.max()) + 1; T1 = int(td.max())
    z = Z / N
    R0f = brentq(lambda R: 1 - z - np.exp(-R * z), 1.0001, 30)
    wa = 1 / np.sqrt(ya + 5.0); wn = 1 / np.sqrt(yn + 5.0)
    out = {}
    # ingenua: SIR ajustado a todo
    def r_sir(p):
        b, g, i0 = np.exp(p)
        I, nu, S = sir(b, g, N, i0, max(tmax, 400))
        return np.r_[(I[td] - ya) * wa, (nu[td] - yn) * wn, [((N - S[-1]) - Z) / (0.005 * Z)]]
    best = None
    for g0 in (0.1, 0.25):
        for R in (1.5, R0f):
            r = least_squares(r_sir, [np.log(R * g0), np.log(g0), np.log(max(ya[0], 1))])
            if best is None or r.cost < best.cost:
                best = r
    b, g, i0 = np.exp(best.x); I = sir(b, g, N, i0, tmax)[0][tz]
    out["ingenua (SIR de manual ajustado a todo)"] = (I, 0.05 * I.max() * np.ones_like(I))
    # extra: SIR con R0 final y gamma = r/(R0-1)
    sl = slice(len(td) // 2, None)
    r_ = np.polyfit(td[sl], np.log(np.maximum(ya[sl], 1)), 1)[0]
    g2 = r_ / (R0f - 1)
    fit = least_squares(lambda p: (sir(R0f * g2, g2, N, np.exp(p[0]), T1)[0][td] - ya) * wa, [np.log(max(ya[0], 1))])
    I2 = sir(R0f * g2, g2, N, np.exp(fit.x[0]), tmax)[0][tz]
    out["SIR con R0 final y γ = r/(R0 − 1)"] = (I2, 0.05 * I2.max() * np.ones_like(I2))
    # identificable constructivo
    ybar = (ya[1:] + ya[:-1]) / 2; dy = ya[1:] - ya[:-1]; nn = yn[1:]
    sel = ybar > 20
    gam = float(np.sum((nn - dy)[sel] * ybar[sel]) / np.sum(ybar[sel] ** 2))
    if R0f > 1 + r_ / gam * 1.02:
        sig = r_ / ((R0f / (1 + r_ / gam)) - 1)
    else:
        sig = 50.0
    fit = least_squares(lambda p: (G.seir(R0f * gam, sig, gam, N, np.exp(p[0]), T1, 1e-7)[0][td] - ya) * wa, [np.log(max(ya[0], 1) * 3)])
    I3 = G.seir(R0f * gam, sig, gam, N, np.exp(fit.x[0]), tmax, 1e-7)[0][tz]
    out["identificable (γ, r y R0 reconciliados)"] = (I3, 0.03 * I3.max() * np.ones_like(I3))
    # familia verdadera ajustada
    def r_seir(p):
        g, s, e0 = np.exp(p)
        I, nu, _ = G.seir(R0f * g, s, g, N, e0, T1, 1e-7)
        return np.r_[(I[td] - ya) * wa, (nu[td] - yn) * wn]
    best = None
    for s0 in (0.15, 0.4, 1.0):
        r = least_squares(r_seir, [np.log(gam), np.log(s0), np.log(30.0)])
        if best is None or r.cost < best.cost:
            best = r
    g, s, e0 = np.exp(best.x); I4 = G.seir(R0f * g, s, g, N, e0, tmax, 1e-7)[0][tz]
    out["familia verdadera ajustada (SEIR)"] = (I4, 0.02 * I4.max() * np.ones_like(I4))
    return out


if __name__ == "__main__":
    correr(leer_pub, referencias, ["familia verdadera ajustada (SEIR)", "identificable (γ, r y R0 reconciliados)",
                                   "ingenua (SIR de manual ajustado a todo)", "SIR con R0 final y γ = r/(R0 − 1)"], n_semillas())
