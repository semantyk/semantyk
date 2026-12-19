#!/usr/bin/env python3
import json, os, sys, tempfile, numpy as np
from scipy.optimize import least_squares, curve_fit
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K)
import verificar, generar
PUB = generar.PUB
t1, s1 = np.loadtxt(os.path.join(PUB, "tecnica_1.csv"), delimiter=",", skiprows=1).T
t2, c2 = np.loadtxt(os.path.join(PUB, "tecnica_2.csv"), delimiter=",", skiprows=1).T
ids, tz = [], []
for l in open(os.path.join(PUB, "tiempos.csv")).readlines()[1:]:
    a, b = l.strip().split(","); ids.append(a); tz.append(float(b))
tz = np.array(tz); A0 = json.load(open(os.path.join(PUB, "condiciones.json")))["A0_molL"]

def resp(B, sd):
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
    json.dump({"y": {i: float(b) for i, b in zip(ids, B)}, "sd": {i: float(s) for i, s in zip(ids, np.broadcast_to(sd, len(ids)))}, "nota": "ref"}, f); f.close()
    return verificar.calificar(f.name)

P = json.load(open(os.path.join(K, "parametros.json")))
testigo = generar.conc(tz, P["A0"], P["k1"], P["k2"])[1]

# identificable: ajuste conjunto A->B->C de primer orden
def res(p):
    k1, k2, eA, eB, b = p
    A, B, C = generar.conc(t1, A0, k1, k2)
    _, _, C2 = generar.conc(t2, A0, k1, k2)
    return np.r_[(eA*A + eB*B + b - s1)/(0.003*np.max(s1)), (C2 - c2)/(0.004*A0)]
best = None
for k1 in [0.01, 0.03, 0.06, 0.1]:
    for k2 in [0.005, 0.015, 0.04, 0.08]:
        if abs(k1-k2) < 1e-3: continue
        try:
            o = least_squares(res, [k1, k2, s1[0], 0.3*s1[0], 0.05], bounds=([1e-4,1e-4,0,0,-1],[1,1,10,10,1]))
        except Exception: continue
        if best is None or o.cost < best.cost: best = o
ident = generar.conc(tz, A0, best.x[0], best.x[1])[1]

# flexible: absorbancia como decaimiento generico (exp + constante) proporcional a A; C con curva sigmoidea generica (Weibull acumulada) ; B por balance
pe, _ = curve_fit(lambda t, a, k, b: a*np.exp(-k*t)+b, t1, s1, p0=[s1[0], 0.05, 0.05], maxfev=20000)
Af = A0*np.exp(-pe[1]*tz)
pw, _ = curve_fit(lambda t, lam, p: A0*(1-np.exp(-(np.maximum(t,0)/lam)**p)), t2, c2, p0=[60, 1.5], maxfev=20000)
Cf = A0*(1-np.exp(-(tz/pw[0])**pw[1]))
flex = np.clip(A0 - Af - Cf, 0, None)
# flexible 2: spline cubico suavizado de C, extrapolacion lineal, misma A
from scipy.interpolate import UnivariateSpline
sp = UnivariateSpline(t2, c2, k=3, s=len(t2)*(0.004*A0)**2)
Cs = np.where(tz < t2.min(), np.clip(sp(t2.min()) + sp.derivative()(t2.min())*(tz-t2.min()), 0, None), np.where(tz > t2.max(), np.minimum(A0, sp(t2.max()) + sp.derivative()(t2.max())*(tz-t2.max())), sp(tz)))
flex2 = np.clip(A0 - Af - Cs, 0, None)
# ingenua: la absorbancia es solo A (exp + base) y A -> C directo: B = 0... en su lugar balance con C interpolado
Ci = np.interp(tz, np.r_[0, t2, 400], np.r_[0, c2, A0])
naive = np.clip(A0 - Af - Ci, 0, None)
print(f"{'referencia':14s} q")
for n, B, s in [("testigo", testigo, 0.005), ("identificable", ident, 0.01), ("flexible", flex, 0.05), ("flexible2", flex2, 0.05), ("ingenua", naive, 0.05)]:
    r = resp(B, s); print(f"{n:14s} {r['q']:.3f}  e={r['valor']:.3f}  crps={r['detalle']['crps']:.3f}")
print("k ajustadas", best.x[:2], "reales", P["k1"], P["k2"])
for bad in ['{"y": {}}', 'no json', json.dumps({"y": {i: 1 for i in ids}, "sd": {i: -1 for i in ids}})]:
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False); f.write(bad); f.close()
    r = verificar.calificar(f.name); print("invalida:", r["valido"], r["q"], r["retro"])
# informativo: rutas intermedias
k1a = pe[1]
o2 = least_squares(lambda p: generar.conc(t2, A0, k1a, p[0])[2] - c2, [0.02], bounds=([1e-4], [1]))
print("info: k1 de absorbancia como si solo A absorbiera + C ->", round(resp(generar.conc(tz, A0, k1a, o2.x[0])[1], 0.01)["q"], 3))
o3 = least_squares(lambda p: generar.conc(t2, A0, p[0], p[1])[2] - c2, [0.02, 0.06], bounds=([1e-4, 1e-4], [1, 1]))
print("info: solo tecnica 2, raiz k1<k2 ->", round(resp(generar.conc(tz, A0, o3.x[0], o3.x[1])[1], 0.01)["q"], 3))
