"""Calibración G01: q de testigo, identificable, flexible, ingenua (+ extra informativa)."""
import json, os, sys
import numpy as np
from scipy.optimize import least_squares
DIR = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, DIR)
from comun_calib import tabla
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G01/publico"

def cargar():
    pat = np.genfromtxt(os.path.join(PUB, "patrones.csv"), delimiter=",", names=True)
    mu = np.genfromtxt(os.path.join(PUB, "muestras.csv"), delimiter=",", names=True, dtype=None, encoding="utf-8")
    obj = [l.strip() for l in open(os.path.join(PUB, "objetivo.csv")).read().split()[1:]]
    return pat, mu, obj

def conjunto(pat, mu, wA=1.0, wB=1.0, wP=1.0):
    """Ajuste conjunto: rA = a1 ln(1+y/a2), rB = b1 y/(1+y/b2), y latente por muestra."""
    yp, rAp, rBp = pat["y"], pat["lectura_A"], pat["lectura_B"]
    rA, rB = mu["lectura_A"], mu["lectura_B"]
    def res(x):
        la1, la2, lb1, lb2 = x[:4]; ly = x[4:]
        a1, a2, b2 = np.exp(la1), np.exp(la2), np.exp(lb2)
        r = [wP * (np.log(a1 * np.log1p(yp / a2)) - np.log(rAp)),
             wP * (lb1 + np.log(yp) - np.log1p(yp / b2) - np.log(rBp)),
             wA * (np.log(a1 * np.log1p(np.exp(ly) / a2)) - np.log(rA)),
             wB * (lb1 + ly - np.log1p(np.exp(ly) / b2) - np.log(rB))]
        return np.concatenate(r)
    lb0 = np.log(np.mean(rBp / yp)); m0 = np.mean(rAp / yp)
    best = None
    for a2 in (5.0, 15.0, 40.0):
        for b2 in (5.0, 15.0, 40.0):
            # y inicial invirtiendo B con b2 supuesto
            den = np.exp(lb0) - rB / b2
            y0 = np.where(den > 0, rB / np.where(den > 0, den, 1), 10 * b2)
            x0 = np.r_[np.log(m0 * a2), np.log(a2), lb0, np.log(b2), np.log(np.clip(y0, 0.05, 1e4))]
            s = least_squares(res, x0)
            if best is None or s.cost < best.cost: best = s
    s = best
    J = s.jac; cov = np.linalg.pinv(J.T @ J) * np.mean(s.fun ** 2)
    ly = s.x[4:]; sdly = np.sqrt(np.clip(np.diag(cov)[4:], 1e-12, None))
    return np.exp(ly), np.exp(ly) * sdly, s.x[:4]

def main():
    pat, mu, obj = cargar(); ids = list(mu["id"])
    idx = [ids.index(k) for k in obj]
    filas = {}
    # testigo: estructura verdadera con pesos de ruido conocidos
    y, sd, _ = conjunto(pat, mu, 1 / 0.004, 1 / 0.004, 1 / 0.02)
    filas["testigo"] = ({k: float(y[i]) for k, i in zip(obj, idx)}, {k: float(sd[i]) for k, i in zip(obj, idx)})
    # identificable: formas del enunciado, ajuste conjunto patrones+muestras, pesos iguales
    y, sd, _ = conjunto(pat, mu)
    filas["identificable"] = ({k: float(y[i]) for k, i in zip(obj, idx)}, {k: float(sd[i]) for k, i in zip(obj, idx)})
    # flexible: curva de calibración genérica por sensor (cuadrática log-log en patrones), promedio
    yp = pat["y"]; preds = []
    for col in ("lectura_A", "lectura_B"):
        c = np.polyfit(np.log(pat[col]), np.log(yp), 2)
        preds.append(np.exp(np.polyval(c, np.log(mu[col]))))
    yf = np.exp(np.mean(np.log(preds), axis=0)); sdf = np.abs(preds[0] - preds[1]) / 2 + 0.05 * yf
    filas["flexible"] = ({k: float(yf[i]) for k, i in zip(obj, idx)}, {k: float(sdf[i]) for k, i in zip(obj, idx)})
    # ingenua: B pasa por cero -> calibración proporcional de B con los patrones
    m = np.sum(yp * pat["lectura_B"]) / np.sum(yp ** 2)
    yn = mu["lectura_B"] / m
    filas["ingenua"] = ({k: float(yn[i]) for k, i in zip(obj, idx)}, {k: float(0.1 * abs(yn[i])) for k, i in zip(obj, idx)})
    # extra (informativa): forma de B ajustada solo con patrones (1/r = 1/(b1 y) + 1/(b1 b2)), invertida
    cc = np.polyfit(1 / yp, 1 / pat["lectura_B"], 1)  # 1/r = cc0 / y + cc1
    den = 1 / mu["lectura_B"] - cc[1]
    yb = np.where(den > 0, cc[0] / np.where(den > 0, den, 1), 1e3)
    filas["extra_B_solo_patrones"] = ({k: float(yb[i]) for k, i in zip(obj, idx)}, {k: float(0.1 * yb[i]) for k, i in zip(obj, idx)})
    tabla(filas, sorted(obj))

if __name__ == "__main__":
    main()
