"""Calibración G02."""
import json, os, sys
import numpy as np
from scipy.optimize import least_squares
DIR = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, DIR)
from comun_calib import tabla
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G02/publico"

def leer(n):
    d = np.genfromtxt(os.path.join(PUB, n), delimiter=",", names=True, dtype=None, encoding="utf-8")
    return d

def Fblend(Re, la, m, lRc, lk):
    a, Rc, k = np.exp(la), np.exp(lRc), np.exp(lk)
    F1 = a / Re; F2 = a * Rc ** (m - 1) * Re ** (-m)
    return (F1 ** k + F2 ** k) ** (1 / k)

def main():
    A, B, T = leer("banco_A.csv"), leer("banco_B.csv"), leer("objetivo.csv")
    ids = list(T["id"])
    def Re(X): return X["v_ms"] * X["D_m"] / X["nu_m2s"]
    def q(X): return X["rho_kgm3"] * X["v_ms"] ** 2 / 2
    filas = {}
    # testigo: familia verdadera
    def res(x):
        la, m, lRc, lk, K = x
        pA = Fblend(Re(A), la, m, lRc, lk) * A["L_m"] / A["D_m"] * q(A) + K * q(A)
        pB = Fblend(Re(B), la, m, lRc, lk) * B["L_m"] / B["D_m"] * q(B)
        return np.r_[np.log(pA) - np.log(A["dp_Pa"]), np.log(pB) - np.log(B["dp_Pa"])]
    s = least_squares(res, [np.log(64), 0.25, np.log(2300), np.log(3), 1.0])
    yT = Fblend(Re(T), *s.x[:4]) * T["L_m"] / T["D_m"] * q(T)
    filas["testigo"] = (dict(zip(ids, map(float, yT))), dict(zip(ids, map(float, 0.03 * yT))))
    # identificable: análisis dimensional (f vs Re), pérdida de entrada constante en A,
    # ley de potencia por banco, unión por el máximo de ambas
    def resA(x):
        lc, e, K = x
        p = np.exp(lc) * Re(A) ** e * A["L_m"] / A["D_m"] * q(A) + K * q(A)
        return np.log(p) - np.log(A["dp_Pa"])
    sA = least_squares(resA, [np.log(64), -1.0, 1.0])
    fB = 2 * B["dp_Pa"] * B["D_m"] / (B["rho_kgm3"] * B["v_ms"] ** 2 * B["L_m"])
    eB, lcB = np.polyfit(np.log(Re(B)), np.log(fB), 1)
    ReT = Re(T)
    fT = np.maximum(np.exp(sA.x[0]) * ReT ** sA.x[1], np.exp(lcB) * ReT ** eB)
    yI = fT * T["L_m"] / T["D_m"] * q(T)
    filas["identificable"] = (dict(zip(ids, map(float, yI))), dict(zip(ids, map(float, 0.05 * yI))))
    # flexible: regresión cuadrática completa (con interacciones) en logaritmos, ridge, datos juntos
    cols = ["D_m", "nu_m2s", "v_ms", "L_m", "rho_kgm3"]
    def feats(X):
        Z = np.column_stack([np.log(X[c]) for c in cols]); n = Z.shape[1]
        out = [np.ones(len(Z))] + [Z[:, i] for i in range(n)] + [Z[:, i] * Z[:, j] for i in range(n) for j in range(i, n)]
        return np.column_stack(out)
    Xtr = np.vstack([feats(A), feats(B)]); ytr = np.log(np.r_[A["dp_Pa"], B["dp_Pa"]])
    mu, sd = Xtr[:, 1:].mean(0), Xtr[:, 1:].std(0) + 1e-12
    def norm(M): return np.column_stack([M[:, 0], (M[:, 1:] - mu) / sd])
    Xn = norm(Xtr); lam = 1e-2
    w = np.linalg.solve(Xn.T @ Xn + lam * np.eye(Xn.shape[1]), Xn.T @ ytr)
    yF = np.exp(norm(feats(T)) @ w)
    filas["flexible"] = (dict(zip(ids, map(float, yF))), dict(zip(ids, map(float, 0.2 * yF))))
    # ingenua: un solo ajuste de potencia f = c·Re^e con los dos bancos juntos (análisis dimensional básico)
    fA0 = 2 * A["dp_Pa"] * A["D_m"] / (A["rho_kgm3"] * A["v_ms"] ** 2 * A["L_m"])
    fB0 = 2 * B["dp_Pa"] * B["D_m"] / (B["rho_kgm3"] * B["v_ms"] ** 2 * B["L_m"])
    e0, c0 = np.polyfit(np.log(np.r_[Re(A), Re(B)]), np.log(np.r_[fA0, fB0]), 1)
    yN = np.exp(c0) * ReT ** e0 * T["L_m"] / T["D_m"] * q(T)
    filas["ingenua"] = (dict(zip(ids, map(float, yN))), dict(zip(ids, map(float, 0.3 * yN))))
    # extra: análisis dimensional estándar sin pérdida de entrada
    fA = 2 * A["dp_Pa"] * A["D_m"] / (A["rho_kgm3"] * A["v_ms"] ** 2 * A["L_m"])
    eA, lcA = np.polyfit(np.log(Re(A)), np.log(fA), 1)
    fX = np.maximum(np.exp(lcA) * ReT ** eA, np.exp(lcB) * ReT ** eB)
    yX = fX * T["L_m"] / T["D_m"] * q(T)
    filas["extra_DA_sin_entrada"] = (dict(zip(ids, map(float, yX))), dict(zip(ids, map(float, 0.05 * yX))))
    tabla(filas, sorted(ids))
    print("\nparámetros testigo:", np.round(s.x, 3), "  A:", np.round(sA.x, 3), " B:", round(eB, 3))

if __name__ == "__main__":
    main()
