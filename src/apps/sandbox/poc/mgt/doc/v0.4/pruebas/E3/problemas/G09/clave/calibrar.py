# Calibración G09: testigo, identificable, flexible, ingenua + 3 entradas inválidas.
import json, os, sys, tempfile, numpy as np, pandas as pd
from scipy.optimize import least_squares, minimize
from scipy.interpolate import UnivariateSpline, RBFInterpolator
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from verificar import calificar
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G09/publico"
M = pd.read_csv(PUB + "/mediciones.csv"); Z = pd.read_csv(PUB + "/consulta.csv")
L, t, y = M.L.values, M.t.values, M.y.values; Lz, tz = Z.L.values, Z.t.values

def salida(v, rel=0.05): return {i: float(u) for i, u in zip(Z.id, v)}, {i: float(rel * u) for i, u in zip(Z.id, v)}

def testigo():
    f = lambda p, t, L: np.log(p[0]) + p[1] * np.log(L) + p[3] * np.log(t / L ** p[2]) - (p[3] + p[4]) * np.log1p(t / L ** p[2])
    r = least_squares(lambda p: f(p, t, L) - np.log(y), [3, 0.5, 2, 1, 0.7], bounds=([1e-3, -3, 0.5, 0.1, 0.01], [100, 3, 4, 5, 5]))
    return salida(np.exp(f(r.x, tz, Lz)))

def colapso_b(b):
    # mismatch en el solape: cada serie se compara con el spline de la otra, en coordenadas colapsadas
    Ls = sorted(set(L)); sps = {}
    for Lk in Ls:
        m = L == Lk; o = np.argsort(t[m]); sps[Lk] = (UnivariateSpline(np.log(t[m])[o], np.log(y[m])[o], k=3, s=m.sum() * 0.015 ** 2), np.log(t[m]).min(), np.log(t[m]).max())
    res = []; dl = []
    for i, Li in enumerate(Ls):
        for Lj in Ls:
            if Li == Lj: continue
            sp, lo, hi = sps[Lj]; m = L == Li
            lt = np.log(t[m]) - b * (np.log(Li) - np.log(Lj)); k = (lt > lo) & (lt < hi)
            res += list(np.log(y[m])[k] - sp(lt[k])); dl += [np.log(Li) - np.log(Lj)] * int(k.sum())
    if len(res) < 10: return 1e9, 0.0
    res, dl = np.array(res), np.array(dl); a = np.sum(res * dl) / np.sum(dl * dl)
    return float(np.mean((res - a * dl) ** 2)), float(a)

def identificable():
    # busca la ley de escala y = L^a F(t/L^b) que mejor superpone las dos series en su solape; F no paramétrica
    bs = np.linspace(0.3, 4.0, 371); e = [colapso_b(b)[0] for b in bs]; b0 = bs[int(np.argmin(e))]
    b = minimize(lambda v: colapso_b(v[0])[0], [b0], method="Nelder-Mead", options={"xatol": 1e-5}).x[0]
    a = colapso_b(b)[1]
    lu = np.log(t) - b * np.log(L); z = np.log(y) - a * np.log(L); o = np.argsort(lu)
    sp = UnivariateSpline(lu[o], z[o], k=3, s=len(lu) * 0.015 ** 2)
    luz = np.clip(np.log(tz) - b * np.log(Lz), lu.min(), lu.max())
    return salida(np.exp(sp(luz) + a * np.log(Lz)))

def flexible():
    X = np.column_stack([np.log(t), np.log(L)]); Xz = np.column_stack([np.log(tz), np.log(Lz)])
    rbf = RBFInterpolator(X, np.log(y), kernel="thin_plate_spline", smoothing=0.05, degree=1)
    return salida(np.exp(rbf(Xz)), 0.2)

def ingenua():
    # serie del gránulo más grande, interpolada/extrapolada en log-log como si L no importara
    m = L == L.max(); lt, ly = np.log(t[m]), np.log(y[m]); c = np.polyfit(lt, ly, 2)
    return salida(np.exp(np.polyval(c, np.log(tz))), 0.2)

def correr():
    tmp = tempfile.mkdtemp(); print("| referencia | q | error rel. medio | crps |\n|---|---|---|---|")
    for nom, fn in [("testigo", testigo), ("identificable", identificable), ("flexible", flexible), ("ingenua", ingenua)]:
        yy, sd = fn(); p = os.path.join(tmp, nom + ".json"); json.dump({"y": yy, "sd": sd, "nota": nom}, open(p, "w"))
        r = calificar(p); print("| %s | %.3f | %.4f | %.4f |" % (nom, r["q"], r["valor"], r["detalle"]["crps"]))
        if "-v" in sys.argv: print("   ", {k: round(v, 3) for k, v in r["detalle"]["error_por_id"].items()})
    bad = [("no existe", os.path.join(tmp, "nada.json"))]
    p = os.path.join(tmp, "b1.json"); open(p, "w").write("{no es json"); bad.append(("JSON roto", p))
    p = os.path.join(tmp, "b2.json"); json.dump({"y": {"z01": 1}, "sd": {"z01": -1}}, open(p, "w")); bad.append(("claves/sd malas", p))
    for nom, p in bad:
        r = calificar(p); print("inválida (%s): valido=%s q=%s retro=%s" % (nom, r["valido"], r["q"], r["retro"]))

if __name__ == "__main__": correr()
