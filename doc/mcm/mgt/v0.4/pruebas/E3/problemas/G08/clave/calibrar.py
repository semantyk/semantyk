# Calibración G08: testigo, identificable, flexible, ingenua + 3 entradas inválidas.
import json, os, sys, tempfile, numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.interpolate import UnivariateSpline
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from verificar import calificar
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G08/publico"
A = pd.read_csv(PUB + "/lab_lento.csv"); B = pd.read_csv(PUB + "/lab_rapido.csv"); Z = pd.read_csv(PUB + "/consulta.csv")
q = np.concatenate([A.caudal, B.caudal]); y = np.concatenate([A.caida_presion, B.caida_presion]); qz = Z.caudal.values

def ajuste_log(f, p0, lb=None, ub=None):
    kw = {} if lb is None else {"bounds": (lb, ub)}
    r = least_squares(lambda p: np.log(np.maximum(f(p, q), 1e-12)) - np.log(y), p0, **kw)
    return lambda x: f(r.x, x)

def salida(f):
    v = f(qz); return {i: float(u) for i, u in zip(Z.id, v)}, {i: float(0.03 * u) for i, u in zip(Z.id, v)}

def testigo():
    f = lambda p, x: p[0] * x + p[1] * x ** 3 / (x + p[2])
    return salida(ajuste_log(f, [1, 0.5, 1.0], [0, 0, 1e-3], [10, 10, 100]))

def identificable():
    # Padé con los límites correctos: lineal en 0, cuadrático en infinito
    f = lambda p, x: x * (p[0] + p[1] * x + p[2] * x ** 2) / (1 + p[3] * x)
    return salida(ajuste_log(f, [1, 0.1, 0.1, 0.1], [0, -10, 0, 0], [10, 10, 10, 10]))

def flexible():
    lq, ly = np.log(q), np.log(y); o = np.argsort(lq)
    sp = UnivariateSpline(lq[o], ly[o], k=3, s=len(lq) * 0.008 ** 2); d = sp.derivative()
    lo, hi = lq.min(), lq.max()
    def f(x):
        lx = np.log(x); out = sp(np.clip(lx, lo, hi))
        out = np.where(lx < lo, sp(lo) + d(lo) * (lx - lo), out); out = np.where(lx > hi, sp(hi) + d(hi) * (lx - hi), out)
        return np.exp(out)
    return salida(f)

def ingenua():
    f = lambda p, x: p[0] * x + p[1] * x ** 2
    return salida(ajuste_log(f, [1, 0.5]))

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
