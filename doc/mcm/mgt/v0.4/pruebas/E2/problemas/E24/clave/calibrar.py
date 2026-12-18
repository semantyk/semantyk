"""Calibración de E24. Referencias (todas salvo el testigo usan solo los datos públicos):
- testigo: ecuación verdadera integrada desde la condición inicial 3.
- identificable: supone dv/dt = F(x) con F polinomio genérico de grado 5 (no la familia exacta);
  (1) derivadas suavizadas: exp. 1 da (x, ẍ); exp. 2 da (c + ∫v, v̇) con desplazamiento c desconocido,
  que se ajusta junto con F; (2) refina por disparo: integra la EDO y ajusta F, c y v2(0) a las series
  observadas; (3) integra desde la condición inicial 3.
- ingenua: oscilador armónico ajustado al experimento 1 (frecuencia y centro), propagado desde la CI 3.
- extras: solo derivadas (sin disparo); F cúbica ajustada solo al experimento 1 (extrapolada).
Más entradas inválidas."""
import os, json, tempfile, importlib.util
import numpy as np, pandas as pd
from scipy.signal import savgol_filter
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.optimize import least_squares, curve_fit, minimize_scalar
AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E24/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp()
e1 = pd.read_csv(os.path.join(PUB, "experimento1.csv")); e2 = pd.read_csv(os.path.join(PUB, "experimento2.csv"))
ci = json.load(open(os.path.join(PUB, "condiciones_iniciales.json")))
tp = pd.read_csv(os.path.join(PUB, "tiempos_prediccion.csv")).t.values
par = json.load(open(os.path.join(AQUI, "parametros.json")))
dt = 0.05; t = e1.t.values; X = e1.x.values; V2 = e2.v.values
x1i, v1i = ci["experimento1"]["x0"], ci["experimento1"]["v0"]; x3, v3 = ci["experimento3"]["x0"], ci["experimento3"]["v0"]


def esc(nombre, x, vv, sx, sv):
    p = os.path.join(TMP, nombre); ids = range(1, len(tp) + 1)
    y = {**{f"x:{i}": float(a) for i, a in zip(ids, x)}, **{f"v:{i}": float(a) for i, a in zip(ids, vv)}}
    sd = {**{f"x:{i}": float(sx) for i in ids}, **{f"v:{i}": float(sv) for i in ids}}
    json.dump({"y": y, "sd": sd, "nota": "calibración"}, open(p, "w"))
    return p


def sim(F, x0, v0, te):
    s = solve_ivp(lambda _t, s: [s[1], F(s[0])], (0, te[-1]), [x0, v0], t_eval=te, rtol=1e-9, atol=1e-11)
    if not s.success or s.y.shape[1] != len(te):
        return np.full((2, len(te)), 1e3)
    return s.y


filas = []
# testigo
a, b, c = par["a"], par["b"], par["c"]
st = sim(lambda x: -(a * x + b * x ** 2 + c * x ** 3), x3, v3, tp)
filas.append(("testigo", v.calificar(esc("t.json", st[0], st[1], 1e-3, 1e-3))))
# identificable
DEG = 5
xs = savgol_filter(X, 15, 4); acc1 = savgol_filter(X, 15, 4, deriv=2, delta=dt)
vs = savgol_filter(V2, 15, 4); acc2 = savgol_filter(V2, 15, 4, deriv=1, delta=dt)
I2 = cumulative_trapezoid(vs, dx=dt, initial=0)


def ajF(c0, deg=DEG):
    xx = np.r_[xs, c0 + I2]; aa = np.r_[acc1, acc2]
    th = np.polyfit(xx, aa, deg); return th, np.sum((np.polyval(th, xx) - aa) ** 2)


cs = np.linspace(-4, 4, 1601); c0 = cs[np.argmin([ajF(cc)[1] for cc in cs])]
c0 = minimize_scalar(lambda cc: ajF(cc)[1], bracket=(c0 - 0.01, c0, c0 + 0.01)).x
thd = ajF(c0)[0]
sd_ = sim(lambda x: np.polyval(thd, x), x3, v3, tp)
filas.append(("extra: solo derivadas (sin disparo), F grado 5", v.calificar(esc("d.json", sd_[0], sd_[1], 0.2, 0.2))))
sx = 0.01 * np.ptp(X); sv = 0.01 * np.ptp(V2)


def resid(p):
    th = p[:DEG + 1]; F = lambda x: np.polyval(th, x)
    return np.r_[(sim(F, x1i, v1i, t)[0] - X) / sx, (sim(F, p[DEG + 1], p[DEG + 2], t)[1] - V2) / sv]


f = least_squares(resid, np.r_[thd, c0, vs[0]], x_scale="jac")
th = f.x[:DEG + 1]
si = sim(lambda x: np.polyval(th, x), x3, v3, tp)
filas.append((f"identificable (F grado 5 + disparo; x2(0)≈{f.x[DEG + 1]:.3f})", v.calificar(esc("i.json", si[0], si[1], 0.01, 0.01))))
# ingenua
fr = np.fft.rfftfreq(len(X), dt); w0 = 2 * np.pi * fr[np.argmax(np.abs(np.fft.rfft(X - X.mean())))]
pp, _ = curve_fit(lambda t, m, A, B, w: m + A * np.cos(w * t) + B * np.sin(w * t), t, X, p0=[X.mean(), X[0] - X.mean(), 0, w0])
m, w = pp[0], pp[3]
xn = m + (x3 - m) * np.cos(w * tp) + v3 / w * np.sin(w * tp); vn = -(x3 - m) * w * np.sin(w * tp) + v3 * np.cos(w * tp)
filas.append(("ingenua (oscilador armónico del exp. 1)", v.calificar(esc("n.json", xn, vn, 0.3, 0.3))))
th1 = np.polyfit(xs, acc1, 3)
s1 = sim(lambda x: np.polyval(th1, x), x3, v3, tp)
filas.append(("extra: F cúbica solo con el exp. 1", v.calificar(esc("e1.json", s1[0], s1[1], 0.3, 0.3))))
print("| referencia | q | ē | crps |\n|---|---|---|---|")
for n, r in filas:
    print(f"| {n} | {r['q']:.3f} | {r.get('valor', float('nan')):.4f} | {r.get('detalle', {}).get('crps', float('nan')):.3f} |")
claves = [f"{o}:{i}" for o in "xv" for i in range(1, 61)]
casos = {"vacio.json": "", "no_json.json": "{x:1}", "sin_sd.json": json.dumps({"y": {k: 0.0 for k in claves}, "nota": "x"}),
         "faltan_v.json": json.dumps({"y": {k: 0.0 for k in claves[:60]}, "sd": {k: 1.0 for k in claves[:60]}, "nota": "x"}),
         "sd_cero.json": json.dumps({"y": {k: 0.0 for k in claves}, "sd": {k: 0.0 for k in claves}, "nota": "x"})}
for nombre, cont in casos.items():
    p = os.path.join(TMP, nombre); open(p, "w").write(cont)
    r = v.calificar(p); print(f"inválida {nombre}: q={r['q']} valido={r['valido']} retro={r['retro']}")
r = v.calificar(os.path.join(TMP, "no_existe.json")); print(f"inexistente: q={r['q']} valido={r['valido']} retro={r['retro']}")
