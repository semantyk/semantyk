import os, sys, json, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from comun_calibrar import evaluar, invalidas
from scipy.signal import savgol_filter
from scipy.interpolate import UnivariateSpline
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G12/publico"
rd = lambda n: np.genfromtxt(os.path.join(PUB, n), delimiter=",", names=True, dtype=None, encoding="utf-8")
CA, CB, Q = rd("camara_A.csv"), rd("camara_B.csv"), rd("consultas.csv"); ids = list(Q["id"]); rq = Q["r_m"]
W = 41

def cinem(C):
    """por órbita: posición, velocidad y aceleración suavizadas (Savitzky-Golay)."""
    out = []
    for o in np.unique(C["orbita"]):
        s = C["orbita"] == o; t = C["t_s"][s]; dt = t[1] - t[0]
        x, y = C["x_m"][s], C["y_m"][s]
        P = np.column_stack([savgol_filter(x, W, 4), savgol_filter(y, W, 4)])
        V = np.column_stack([savgol_filter(x, W, 4, deriv=1, delta=dt), savgol_filter(y, W, 4, deriv=1, delta=dt)])
        A = np.column_stack([savgol_filter(x, W, 4, deriv=2, delta=dt), savgol_filter(y, W, 4, deriv=2, delta=dt)])
        k = slice(W, -W)
        out.append((t[k], P[k], V[k], A[k]))
    return out

def radial(P, Acc):
    r = np.hypot(P[:, 0], P[:, 1]); return r, -(Acc * P).sum(1) / r

def a_inercial_B(om):
    rr, gg = [], []
    for t, P, V, Acc in cinem(CB):
        ai = Acc - 2 * om * np.column_stack([V[:, 1], -V[:, 0]]) - om ** 2 * P
        r, g = radial(P, ai); rr.append(r); gg.append(g)
    return np.concatenate(rr), np.concatenate(gg)

def datos_A():
    rr, gg = [], []
    for t, P, V, Acc in cinem(CA):
        r, g = radial(P, Acc); rr.append(r); gg.append(g)
    return np.concatenate(rr), np.concatenate(gg)

def estimar_omega():
    num = den = 0.0
    for t, P, V, Acc in cinem(CB):
        r = np.hypot(P[:, 0], P[:, 1]); th = np.column_stack([-P[:, 1], P[:, 0]]) / r[:, None]
        vr = (V * P).sum(1) / r; at = (Acc * th).sum(1)
        num += np.sum(-at * 2 * vr); den += np.sum(4 * vr ** 2)
    return num / den

def ajuste_log(r, g, base):
    ok = g > 0
    X = base(r[ok]); b, *_ = np.linalg.lstsq(X, np.log(g[ok]), rcond=None)
    res = np.log(g[ok]) - X @ b
    return np.exp(base(rq) @ b), res.std()

def testigo():
    om = json.load(open(os.path.join(D, "parametros.json")))["omega_B"]
    rA, gA = datos_A(); rB, gB = a_inercial_B(om)
    y, s = ajuste_log(np.r_[rA, rB], np.r_[gA, gB], lambda r: np.column_stack([np.ones_like(r), np.log(r), r]))
    return y, 0.03 * y

def identificable():
    om = estimar_omega()
    rA, gA = datos_A(); rB, gB = a_inercial_B(om)
    y, s = ajuste_log(np.r_[rA, rB], np.r_[gA, gB], lambda r: np.column_stack([np.ones_like(r), np.log(r), np.log(r) ** 2]))
    return y, 0.08 * y

def _spline_ext(r, g, sbias=False):
    ok = g > 0; lr, lg = np.log(r[ok]), np.log(g[ok]); o = np.argsort(lr); lr, lg = lr[o], lg[o]
    # promedios por intervalos para un spline robusto
    bins = np.linspace(lr[0], lr[-1], 40); idx = np.digitize(lr, bins)
    xm = np.array([lr[idx == i].mean() for i in np.unique(idx)]); ym = np.array([lg[idx == i].mean() for i in np.unique(idx)])
    sp = UnivariateSpline(xm, ym, k=3, s=len(xm) * 0.002)
    x = np.log(rq); out = sp(x)
    lo, hi = xm[0], xm[-1]
    out = np.where(x < lo, sp(lo) + sp.derivative()(lo) * (x - lo), out)
    out = np.where(x > hi, sp(hi) + sp.derivative()(hi) * (x - hi), out)
    return np.exp(out)

def flexible():
    # spline en log-log de la aceleración radial aparente de ambas cámaras juntas, extrapolación lineal
    rA, gA = datos_A(); rB, gB = a_inercial_B(0.0)
    y = _spline_ext(np.r_[rA, rB], np.r_[gA, gB]); return y, 0.1 * y

def flexible_grad():
    # polinomio cúbico en log-log por mínimos cuadrados con ambas cámaras, sin corrección de marco
    rA, gA = datos_A(); rB, gB = a_inercial_B(0.0)
    y, s = ajuste_log(np.r_[rA, rB], np.r_[gA, gB], lambda r: np.column_stack([np.log(r) ** k for k in range(4)]))
    return y, 0.1 * y

def flexible_fuente():
    # spline por cámara (sesgo propio de cada fuente); cada consulta usa la cámara más cercana, extrapolación lineal log-log
    rA, gA = datos_A(); rB, gB = a_inercial_B(0.0)
    yA = _spline_ext(rA, gA); yB = _spline_ext(rB, gB)
    y = np.where(rq < 2.4, yA, yB); return y, 0.1 * y

def ingenua():
    # ley de potencia ajustada solo con la cámara A (la del laboratorio)
    rA, gA = datos_A()
    y, s = ajuste_log(rA, gA, lambda r: np.column_stack([np.ones_like(r), np.log(r)])); return y, 0.1 * y

if __name__ == "__main__":
    print("omega estimada:", round(estimar_omega(), 5))
    print("| referencia | q | ē | crps |\n|---|---|---|---|")
    for nom, fn in (("testigo", testigo), ("identificable", identificable), ("flexible", flexible), ("flexible_cub", flexible_grad), ("flexible_fuente", flexible_fuente), ("ingenua", ingenua)):
        y, sd = fn(); evaluar(nom, y, sd, ids)
    invalidas(ids)
