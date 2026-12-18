import json, os, sys, tempfile
import numpy as np
from scipy.optimize import least_squares
from scipy.interpolate import UnivariateSpline
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from verificar import calificar
PUB = '/mnt/project-files/mgt/pruebas/E3/problemas/G13/publico'
ld = lambda n: np.loadtxt(os.path.join(PUB, n), delimiter=',', skiprows=1, dtype=str)
A = ld('termometro_A.csv').astype(float); B = ld('sensor_B.csv').astype(float); Z = ld('consulta.csv')
ids = list(Z[:, 0]); tz = Z[:, 1].astype(float)
Ta, P1, P2, t1, t2 = None, None, None, 15.0, 35.0
# constantes públicas (están en el enunciado)
pub = json.load(open(os.path.join(D, 'parametros.json')))
Ta, P1, P2 = pub['Ta'], pub['P1'], pub['P2']

def rise(t, tau, G):
    t = np.asarray(t, float)
    Rt1 = G * P1 * (1 - np.exp(-t1 / tau))
    r1 = G * P1 * (1 - np.exp(-np.minimum(t, t1) / tau))
    r2 = Rt1 * np.exp(-(np.minimum(t, t2) - t1) / tau)
    Rt2 = Rt1 * np.exp(-(t2 - t1) / tau)
    r3 = Rt2 * np.exp(-(t - t2) / tau) + G * P2 * (1 - np.exp(-(t - t2) / tau))
    return np.where(t <= t1, r1, np.where(t <= t2, r2, r3))

def lagged(tB, tau, G, ts, y0=None):
    dt = 0.01; tt = np.arange(t1, t2 + 1e-9, dt); T = Ta + rise(tt, tau, G)
    al = dt / ts; y = np.empty_like(tt); y[0] = Ta if y0 is None else y0
    for i in range(1, tt.size):
        y[i] = y[i - 1] + al * (0.5 * (T[i] + T[i - 1]) - y[i - 1]) / (1 + 0.5 * al)
    return np.interp(tB, tt, y)

def out(pred, sd):
    f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False)
    json.dump({'y': {i: float(v) for i, v in zip(ids, pred)}, 'sd': {i: float(s) for i, s in zip(ids, sd)}, 'nota': ''}, f); f.close()
    return f.name

def testigo():
    def res(x):
        c0, c1, tau, G, ts = x
        rA = (A[:, 1] - (c0 + c1 * (1 - np.exp(-A[:, 0] / tau)))) / 0.03
        rB = (B[:, 1] - lagged(B[:, 0], tau, G, ts)) / 0.04
        return np.r_[rA, rB]
    x = least_squares(res, [A[0, 1], A[-1, 1] - A[0, 1], 9, 0.5, 2], bounds=([-50, 0, 1, 0.01, 0.1], [100, 100, 50, 5, 10])).x
    return Ta + rise(tz, x[2], x[3])

def identificable():
    # primer orden para el sistema y para el sensor B (estado inicial del sensor libre); A afín
    def res(x):
        c0, c1, tau, G, ts, y0 = x
        rA = (A[:, 1] - (c0 + c1 * (1 - np.exp(-A[:, 0] / tau)))) / 0.03
        rB = (B[:, 1] - lagged(B[:, 0], tau, G, ts, y0)) / 0.04
        return np.r_[rA, rB]
    x = least_squares(res, [A[0, 1], A[-1, 1] - A[0, 1], 9, 0.5, 1, B[0, 1]], bounds=([-50, 0, 1, 0.01, 0.1, 0], [100, 100, 50, 5, 10, 100])).x
    return Ta + rise(tz, x[2], x[3])

def flexible():
    # respuesta al escalón empírica: A desplazado para arrancar en Ta (corrección de sesgo solo de cero),
    # suavizado con spline; superposición: decaimiento de B extrapolado (spline en log) + escalón escalado P2/P1
    sA = UnivariateSpline(A[:, 0], A[:, 1], s=A.shape[0] * 0.03 ** 2)
    a0 = float(sA(0.0)); step = lambda u: (sA(np.clip(u, 0, A[-1, 0])) - a0) * P2 / P1  # plano tras 15 min
    m = B[:, 0] >= t2 - 10
    cb = np.polyfit(B[m, 0], np.log(np.maximum(B[m, 1] - Ta, 1e-3)), 1)
    dec = np.exp(np.polyval(cb, tz))
    return Ta + dec + step(tz - t2)

def ingenua():
    # A crudo como temperatura verdadera; escalón de A escalado; parte de la última lectura de B
    def res(x):
        c0, c1, tau = x
        return A[:, 1] - (c0 + c1 * (1 - np.exp(-A[:, 0] / tau)))
    c0, c1, tau = least_squares(res, [A[0, 1], 10, 9]).x
    G = c1 / P1 / (1 - np.exp(-t1 / tau))
    R2 = B[-1, 1] - Ta
    r = R2 * np.exp(-(tz - t2) / tau) + G * P2 * (1 - np.exp(-(tz - t2) / tau))
    return Ta + r

if __name__ == '__main__':
    print('| referencia | q | e_medio | crps |'); print('|---|---|---|---|')
    for n, fn in [('testigo', testigo), ('identificable', identificable), ('flexible', flexible), ('ingenua', ingenua)]:
        p = fn(); r = calificar(out(p, np.full(len(p), 0.3)))
        print('| %s | %.3f | %.4f | %.4f |' % (n, r['q'], r['valor'], r['detalle']['crps']))
    for n, txt in [('no-json', 'hola'), ('claves', '{"y":{"c01":1},"sd":{"c01":1}}'),
                   ('sd<=0', json.dumps({'y': {i: 1.0 for i in ids}, 'sd': {i: 0.0 for i in ids}}))]:
        f = tempfile.NamedTemporaryFile('w', delete=False, suffix='.json'); f.write(txt); f.close()
        r = calificar(f.name); print('inválida %s: valido=%s q=%.2f | %s' % (n, r['valido'], r['q'], r['retro']))
