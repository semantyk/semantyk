import os, sys, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from comun_calibrar import evaluar, invalidas
from scipy.optimize import least_squares
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G11/publico"
rd = lambda n: np.genfromtxt(os.path.join(PUB, n), delimiter=",", names=True, dtype=None, encoding="utf-8")
A, B, Q = rd("montaje_A.csv"), rd("montaje_B.csv"), rd("consultas.csv"); ids = list(Q["id"])
fac = lambda T: np.sqrt((T + 273.15) / 273.15)
def mf(tipo, n):  # f*longitud_efectiva/c
    return np.where(tipo == "cerrado", (2 * n - 1) / 4.0, n / 2.0)
tA = np.full(len(A), "cerrado"); tB = np.full(len(B), "abierto")

def modelo_conj(p, tipo, n, L, r, T, conA=True):
    c0, beta, eps = p
    ne = np.where(tipo == "cerrado", 1.0, 2.0)
    e = np.where(tipo == "cerrado", eps, 0.0) if conA else 0.0
    return mf(tipo, n) * c0 * fac(T) / (L + e + ne * beta * r)

def testigo():
    tipo = np.concatenate([tA, tB]); n = np.concatenate([A["modo"], B["modo"]]); L = np.concatenate([A["longitud_m"], B["longitud_m"]])
    r = np.concatenate([A["radio_m"], B["radio_m"]]); T = np.concatenate([A["temperatura_C"], B["temperatura_C"]]); f = np.concatenate([A["frecuencia_Hz"], B["frecuencia_Hz"]])
    sol = least_squares(lambda p: np.log(modelo_conj(p, tipo, n, L, r, T)) - np.log(f), [340, 0.6, 0.0])
    y = modelo_conj(sol.x, Q["tipo"], Q["modo"], Q["longitud_m"], Q["radio_m"], Q["temperatura_C"], conA=False)
    return y, 0.01 * y

def identificable():
    # por montaje: f = m c(T) / (L + e_s + d_s r), con c0_s, e_s, d_s libres por montaje; e_s es error de escala -> 0 en consultas
    y = np.zeros(len(Q))
    for tipo, X in (("cerrado", A), ("abierto", B)):
        g = lambda p, n, L, r, T, e=True: mf(np.full(len(n), tipo), n) * p[0] * fac(T) / (L + (p[2] if e else 0) + p[1] * r)
        sol = least_squares(lambda p: np.log(g(p, X["modo"], X["longitud_m"], X["radio_m"], X["temperatura_C"])) - np.log(X["frecuencia_Hz"]), [340, 0.6, 0.0])
        sel = Q["tipo"] == tipo
        y[sel] = g(sol.x, Q["modo"][sel], Q["longitud_m"][sel], Q["radio_m"][sel], Q["temperatura_C"][sel], e=False)
    return y, 0.03 * y

def flexible():
    # regresión polinómica de grado 2 por montaje en log f con (log L, log m, r, T) y sus interacciones
    y = np.zeros(len(Q))
    for tipo, X in (("cerrado", A), ("abierto", B)):
        def F(n, L, r, T):
            a = [np.log(L), np.log(mf(np.full(len(n), tipo), n)), r * 100, T / 10]
            cols = [np.ones(len(n))] + a + [a[i] * a[j] for i in range(4) for j in range(i, 4) if not (i == 1 and j == 1)]
            return np.column_stack(cols)
        Xm = F(X["modo"], X["longitud_m"], X["radio_m"], X["temperatura_C"])
        lam = 1e-3
        b = np.linalg.solve(Xm.T @ Xm + lam * np.eye(Xm.shape[1]), Xm.T @ np.log(X["frecuencia_Hz"]))
        sel = Q["tipo"] == tipo
        y[sel] = np.exp(F(Q["modo"][sel], Q["longitud_m"][sel], Q["radio_m"][sel], Q["temperatura_C"][sel]) @ b)
    return y, 0.05 * y

def flexible_lin():
    # regresión log-lineal por montaje: log f ~ log m + log L + r + T + r/L
    y = np.zeros(len(Q))
    for tipo, X in (("cerrado", A), ("abierto", B)):
        def F(n, L, r, T):
            return np.column_stack([np.ones(len(n)), np.log(mf(np.full(len(n), tipo), n)), np.log(L), r * 100, T / 10, r / L])
        b, *_ = np.linalg.lstsq(F(X["modo"], X["longitud_m"], X["radio_m"], X["temperatura_C"]), np.log(X["frecuencia_Hz"]), rcond=None)
        sel = Q["tipo"] == tipo
        y[sel] = np.exp(F(Q["modo"][sel], Q["longitud_m"][sel], Q["radio_m"][sel], Q["temperatura_C"][sel]) @ b)
    return y, 0.05 * y

def flexible_pool():
    # una sola regresión log-lineal con ambos montajes e indicador de montaje (corrección de sesgo por fuente)
    def F(tipo, n, L, r, T):
        s = (tipo == "abierto").astype(float)
        return np.column_stack([np.ones(len(n)), s, np.log(mf(tipo, n)), np.log(L), np.log(fac(T)), r * 100, s * r * 100, np.log(L) ** 2])
    X = np.concatenate([A, B]); tipo = np.concatenate([tA, tB])
    b, *_ = np.linalg.lstsq(F(tipo, X["modo"], X["longitud_m"], X["radio_m"], X["temperatura_C"]), np.log(X["frecuencia_Hz"]), rcond=None)
    y = np.exp(F(Q["tipo"], Q["modo"], Q["longitud_m"], Q["radio_m"], Q["temperatura_C"]) @ b)
    return y, 0.05 * y

def solo_extremo():
    # corrección de extremo por montaje (c0_s, d_s), sin detectar el cero de escala
    y = np.zeros(len(Q))
    for tipo, X in (("cerrado", A), ("abierto", B)):
        g = lambda p, n, L, r, T: mf(np.full(len(n), tipo), n) * p[0] * fac(T) / (L + p[1] * r)
        sol = least_squares(lambda p: np.log(g(p, X["modo"], X["longitud_m"], X["radio_m"], X["temperatura_C"])) - np.log(X["frecuencia_Hz"]), [340, 0.6])
        sel = Q["tipo"] == tipo
        y[sel] = g(sol.x, Q["modo"][sel], Q["longitud_m"][sel], Q["radio_m"][sel], Q["temperatura_C"][sel])
    return y, 0.03 * y

def ingenua():
    # velocidad del sonido de cada montaje con la fórmula de libro sin corrección de extremo
    y = np.zeros(len(Q))
    for tipo, X in (("cerrado", A), ("abierto", B)):
        c0 = np.mean(X["frecuencia_Hz"] * X["longitud_m"] / mf(np.full(len(X), tipo), X["modo"]) / fac(X["temperatura_C"]))
        sel = Q["tipo"] == tipo
        y[sel] = mf(Q["tipo"][sel], Q["modo"][sel]) * c0 * fac(Q["temperatura_C"][sel]) / Q["longitud_m"][sel]
    return y, 0.05 * y

if __name__ == "__main__":
    print("| referencia | q | ē | crps |\n|---|---|---|---|")
    for nom, fn in (("testigo", testigo), ("identificable", identificable), ("flexible_poli2", flexible), ("flexible_lin", flexible_lin), ("flexible_pool", flexible_pool), ("solo_extremo", solo_extremo), ("ingenua", ingenua)):
        y, sd = fn(); evaluar(nom, y, sd, ids)
    invalidas(ids)
