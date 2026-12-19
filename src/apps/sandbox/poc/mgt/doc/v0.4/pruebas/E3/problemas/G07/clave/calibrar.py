# Calibración G07: testigo, identificable, flexible, ingenua + 3 entradas inválidas.
import json, os, sys, tempfile, numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.interpolate import UnivariateSpline
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from verificar import calificar
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G07/publico"
si = pd.read_csv(PUB + "/sitios.csv"); vi = pd.read_csv(PUB + "/visitas.csv"); ce = pd.read_csv(PUB + "/censo.csv")
cov = dict(zip(si.sitio, si.cobertura)); Ncen = dict(zip(ce.sitio, ce.N))
obj = sorted(si.sitio[si.tipo == "objetivo"]); lab = [s for s in si.sitio if si.set_index("sitio").tipo[s] != "objetivo"]
AB = vi[vi.sitio.isin(lab)].copy(); AB["lA"] = np.log(AB.conteo_A.astype(float)); AB["lB"] = np.log(AB.conteo_B.astype(float))

def fe_fit(col, basis):
    # log cuenta = efecto de sitio + basis(w)·beta  (efectos fijos por sitio)
    sites = sorted(AB.sitio.unique()); idx = {s: i for i, s in enumerate(sites)}
    X = np.zeros((len(AB), len(sites) + basis(np.array([0.0])).shape[1]))
    for r, s in enumerate(AB.sitio): X[r, idx[s]] = 1
    X[:, len(sites):] = basis(AB.viento.values)
    beta = np.linalg.lstsq(X, AB[col].values, rcond=None)[0]
    return dict(zip(sites, beta[:len(sites)])), beta[len(sites):]

def resolver(basisB, pA_fit):
    alpha, gb = fe_fit("lB", basisB)
    g = lambda w: basisB(np.atleast_1d(w)) @ gb
    cen = AB[AB.sitio.isin(Ncen)]
    lpB0 = np.mean(cen.lB - np.log(cen.sitio.map(Ncen)) - g(cen.viento.values))
    Nest = {s: np.exp(alpha[s] - lpB0) for s in alpha}
    for s in Ncen: Nest[s] = Ncen[s]
    df = AB.groupby("sitio").lA.mean()
    c = np.array([cov[s] for s in df.index]); r = df.values - np.log([Nest[s] for s in df.index])
    fA = pA_fit(c, r)
    y = {}; sd = {}
    for s in obj:
        v = vi[vi.sitio == s]
        if v.conteo_A.notna().all() and str(v.conteo_A.iloc[0]) != "":
            a = v.conteo_A.astype(float).mean(); y[s] = float(a / np.exp(fA(cov[s])))
        else:
            b = v.conteo_B.astype(float).values; y[s] = float(np.mean(b / np.exp(lpB0 + g(v.viento.values))))
        sd[s] = 0.06 * y[s]
    return y, sd

def testigo():
    basis = lambda w: -(np.atleast_1d(w) ** 2)[:, None]
    def pA_fit(c, r):
        f = lambda p, c: np.log(p[0] / (1 + np.exp((c - p[1]) / p[2])) + p[3])
        p = least_squares(lambda p: f(p, c) - r, [0.5, 0.5, 0.1, 0.05], bounds=([0, 0, 0.01, 0], [1, 1, 1, 1])).x
        return lambda x: f(p, x)
    return resolver(basis, pA_fit)

def identificable():
    basis = lambda w: np.column_stack([np.atleast_1d(w) ** k for k in (1, 2, 3)])
    def pA_fit(c, r):
        o = np.argsort(c); sp = UnivariateSpline(c[o], r[o], k=3, s=len(c) * 0.06 ** 2)
        lo, hi = c.min(), c.max()
        return lambda x: float(sp(np.clip(x, lo, hi)))
    return resolver(basis, pA_fit)

def flexible():
    # spline por fuente con corrección de sesgo, entrenado con las parcelas con N conocido
    cen = AB[AB.sitio.isin(Ncen)].copy(); cen["lN"] = np.log(cen.sitio.map(Ncen).astype(float))
    ga = cen.groupby("sitio").agg(lA=("lA", "mean"), lN=("lN", "first")); ca = np.array([cov[s] for s in ga.index])
    o = np.argsort(ca); spA = UnivariateSpline(ca[o], (ga.lN - ga.lA).values[o], k=1, s=len(ca) * 0.03 ** 2)
    w = cen.viento.values; o = np.argsort(w); spB = UnivariateSpline(w[o], (cen.lN - cen.lB).values[o], k=1, s=len(w) * 0.03 ** 2)
    y = {}; sd = {}
    for s in obj:
        v = vi[vi.sitio == s]
        if s <= "z06": y[s] = float(v.conteo_A.astype(float).mean() * np.exp(spA(cov[s])))
        else: y[s] = float(np.mean(v.conteo_B.astype(float).values * np.exp(spB(v.viento.values))))
        sd[s] = 0.1 * y[s]
    return y, sd

def ingenua():
    cen = AB[AB.sitio.isin(Ncen)]; N = cen.sitio.map(Ncen).astype(float)
    rA = np.mean(cen.conteo_A / N); rB = np.mean(cen.conteo_B / N); y = {}; sd = {}
    for s in obj:
        v = vi[vi.sitio == s]
        y[s] = float(v.conteo_A.astype(float).mean() / rA) if s <= "z06" else float(v.conteo_B.astype(float).mean() / rB)
        sd[s] = 0.1 * y[s]
    return y, sd

def correr():
    tmp = tempfile.mkdtemp(); print("| referencia | q | error rel. medio | crps |\n|---|---|---|---|")
    for nom, fn in [("testigo", testigo), ("identificable", identificable), ("flexible", flexible), ("ingenua", ingenua)]:
        y, sd = fn(); p = os.path.join(tmp, nom + ".json"); json.dump({"y": y, "sd": sd, "nota": nom}, open(p, "w"))
        r = calificar(p); print("| %s | %.3f | %.4f | %.4f |" % (nom, r["q"], r["valor"], r["detalle"]["crps"]))
    bad = [("no existe", os.path.join(tmp, "nada.json"))]
    p = os.path.join(tmp, "b1.json"); open(p, "w").write("{no es json"); bad.append(("JSON roto", p))
    p = os.path.join(tmp, "b2.json"); json.dump({"y": {"z01": 1}, "sd": {"z01": -1}}, open(p, "w")); bad.append(("claves/sd malas", p))
    for nom, p in bad:
        r = calificar(p); print("inválida (%s): valido=%s q=%s retro=%s" % (nom, r["valido"], r["q"], r["retro"]))

if __name__ == "__main__": correr()
