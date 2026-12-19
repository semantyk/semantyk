import os, sys, json, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from comun_calibrar import evaluar, invalidas
from scipy.interpolate import RBFInterpolator
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G10/publico"

def leer(n):
    a = np.genfromtxt(os.path.join(PUB, n), delimiter=",", names=True, dtype=None, encoding="utf-8")
    return a
AB, BA = leer("bitacora_AB.csv"), leer("bitacora_BA.csv")
Q = leer("consultas.csv"); ids = list(Q["id"])
mAB = AB["llegada_reloj_destino"] - AB["salida_reloj_origen"]
mBA = BA["llegada_reloj_destino"] - BA["salida_reloj_origen"]
tAB = AB["salida_reloj_origen"] / 1440; tBA = BA["salida_reloj_origen"] / 1440  # aprox. días
qs = np.where(Q["sentido"] == "AB", 1.0, -1.0); qL = Q["carga_t"]; qt = Q["salida_reloj_A"] / 1440

def conjunto(basesL):
    # medido = T(L) + s*(c + r t), T con base dada; ajuste conjunto por mínimos cuadrados
    def X(L, t, s):
        return np.column_stack([basesL(L), s, s * t])
    Xa = np.vstack([X(AB["carga_t"], tAB, np.ones(len(tAB))), X(BA["carga_t"], tBA, -np.ones(len(tBA)))])
    y = np.concatenate([mAB, mBA])
    b, *_ = np.linalg.lstsq(Xa, y, rcond=None)
    res = y - Xa @ b; s = res.std()
    return X(qL, qt, qs) @ b, np.full(len(qL), s)

def testigo():
    return conjunto(lambda L: np.column_stack([np.ones_like(L), L, L ** 2]))

def identificable():
    # T(L) como spline cúbico natural genérico (5 nodos) + desfase lineal con signo opuesto por sentido
    kn = np.linspace(1.5, 18.5, 5)
    def base(L):
        cols = [np.ones_like(L), L]
        for kk in kn[1:-1]:
            cols.append(np.clip(L - kk, 0, None) ** 3)
        return np.column_stack(cols)
    return conjunto(base)

def flexible():
    # spline de placa delgada suavizado por bitácora sobre (día, carga), predice cada sentido con su propia superficie
    out = np.zeros(len(qL))
    for s, A, m, t in ((1, AB, mAB, tAB), (-1, BA, mBA, tBA)):
        Xs = np.column_stack([t / 25, A["carga_t"] / 17])
        f = RBFInterpolator(Xs, m, kernel="thin_plate_spline", smoothing=len(m) * 0.05)
        sel = qs == s
        out[sel] = f(np.column_stack([qt[sel] / 25, qL[sel] / 17]))
    return out, np.full(len(qL), 3.0)

def flexible2():
    # polinomio cuadrático en (día, carga) por bitácora (corrección de sesgo por fuente implícita)
    out = np.zeros(len(qL))
    for s, A, m, t in ((1, AB, mAB, tAB), (-1, BA, mBA, tBA)):
        def X(t, L): return np.column_stack([np.ones_like(t), t, L, t * L, t ** 2, L ** 2])
        b, *_ = np.linalg.lstsq(X(t, A["carga_t"]), m, rcond=None)
        sel = qs == s
        out[sel] = X(qt[sel], qL[sel]) @ b
    return out, np.full(len(qL), 3.0)

def ingenua():
    # regresión lineal estándar por bitácora: registrado ~ a + b*carga + c*día
    out = np.zeros(len(qL))
    for s, A, m, t in ((1, AB, mAB, tAB), (-1, BA, mBA, tBA)):
        X = lambda t, L: np.column_stack([np.ones_like(t), L, t])
        b, *_ = np.linalg.lstsq(X(t, A["carga_t"]), m, rcond=None)
        sel = qs == s; out[sel] = X(qt[sel], qL[sel]) @ b
    return out, np.full(len(qL), 3.0)

def solo_carga():
    out = np.zeros(len(qL))
    for s, A, m in ((1, AB, mAB), (-1, BA, mBA)):
        p = np.polyfit(A["carga_t"], m, 1); sel = qs == s; out[sel] = np.polyval(p, qL[sel])
    return out, np.full(len(qL), 3.0)

if __name__ == "__main__":
    print("| referencia | q | ē | crps |\n|---|---|---|---|")
    for nom, fn in (("testigo", testigo), ("identificable", identificable), ("flexible", flexible),
                    ("flexible_poly2", flexible2), ("ingenua", ingenua), ("solo_carga", solo_carga)):
        y, sd = fn(); evaluar(nom, y, sd, ids)
    invalidas(ids)
