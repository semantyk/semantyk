"""Calibración G03."""
import os, sys
import numpy as np
from scipy.optimize import least_squares
DIR = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, DIR)
from comun_calib import tabla
from modelo import Z, escalon
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G03/publico"
K = ["R1", "C1", "R2", "C2"]

def ajustar(t, v, f, zm, usar_t=True, con_rs=True, wt=1.0, wz=1.0, semillas=40):
    rng = np.random.default_rng(1)
    def unpack(x):
        R1, C1, R2, C2 = np.exp(x[:4]); g = np.exp(x[4]); rs = np.exp(x[5]) if con_rs else 0.0
        return R1, C1, R2, C2, g, rs
    def res(x):
        R1, C1, R2, C2, g, rs = unpack(x)
        rz = wz * (np.log(np.abs(Z(f, R1, C1, R2, C2, rs))) - np.log(zm))
        if not usar_t: return rz
        rt = wt * (escalon(t, R1, C1, R2, C2, g) - v) / np.max(np.abs(v))
        return np.r_[rt, rz]
    best = None
    n = 6 if con_rs else 5
    for _ in range(semillas):
        x0 = np.r_[rng.uniform(np.log(0.3), np.log(30), 4), np.log(np.max(v)), np.log(rng.uniform(0.1, 5))][:n]
        try:
            s = least_squares(res, x0, x_scale=1.0, max_nfev=3000)
        except Exception:
            continue
        if np.all(np.isfinite(s.fun)) and (best is None or s.cost < best.cost): best = s
    J = best.jac; cov = np.linalg.pinv(J.T @ J) * (2 * best.cost / max(1, len(best.fun) - n))
    vals = np.exp(best.x[:4]); sd = vals * np.sqrt(np.clip(np.diag(cov)[:4], 1e-10, None))
    return dict(zip(K, map(float, vals))), dict(zip(K, map(float, sd))), best

def main():
    E = np.genfromtxt(os.path.join(PUB, "escalon.csv"), delimiter=",", names=True)
    I = np.genfromtxt(os.path.join(PUB, "impedancia.csv"), delimiter=",", names=True)
    t, v, f, zm = E["t_ms"], E["lectura"], I["f_Hz"], I["modulo_kohm"]
    filas = {}
    # testigo: modelo verdadero (serie de cables + ganancia), pesos con los ruidos verdaderos
    y, sd, _ = ajustar(t, v, f, zm, wt=1 / 0.003, wz=1 / 0.01)
    filas["testigo"] = (y, sd)
    # identificable: el ajuste conjunto sin resistencia serie deja residuos sistemáticos ->
    # se añade un elemento serie de molestia; pesos iguales por fuente (normalizados por n)
    y, sd, s = ajustar(t, v, f, zm, wt=1 / np.sqrt(len(t)), wz=1 / np.sqrt(len(f)))
    filas["identificable"] = (y, sd)
    # flexible: ajuste conjunto de ambas fuentes con la escalera tal cual (sin elemento serie)
    y, sd, s0 = ajustar(t, v, f, zm, con_rs=False, wt=1 / np.sqrt(len(t)), wz=1 / np.sqrt(len(f)))
    filas["flexible"] = (y, sd)
    # ingenua: solo el espectro de impedancia, escalera tal cual
    y, sd, _ = ajustar(t, v, f, zm, usar_t=False, con_rs=False)
    filas["ingenua"] = (y, sd)
    tabla(filas, K)
    print("\ncosto conjunto sin rs: %.3g ; con rs: %.3g" % (s0.cost, s.cost))

if __name__ == "__main__":
    main()
