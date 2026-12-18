"""Geometría de E18: polígono simple, pertenencia (cerrada), distancia al polígono, y optimización de
dispersión máxima (penalización + L-BFGS + bisección, pulido con SLSQP). Solo numpy/scipy."""
import time
import numpy as np
from scipy.optimize import minimize


def dentro(P, V):
    """True si cada punto de P está en el polígono cerrado V (regla par-impar)."""
    x, y = P[:, 0:1], P[:, 1:2]
    x1, y1 = V[:, 0][None], V[:, 1][None]; x2, y2 = np.roll(V[:, 0], -1)[None], np.roll(V[:, 1], -1)[None]
    cruza = ((y1 > y) != (y2 > y)) & (x < (x2 - x1) * (y - y1) / np.where(y2 == y1, 1e-300, y2 - y1) + x1)
    return (cruza.sum(1) % 2 == 1)


def dist_borde(P, V):
    A = V; B = np.roll(V, -1, 0); AB = B - A
    t = np.clip(((P[:, None, :] - A[None]) * AB[None]).sum(-1) / np.maximum((AB ** 2).sum(-1), 1e-300)[None], 0, 1)
    C = A[None] + t[..., None] * AB[None]
    D = np.sqrt(((P[:, None, :] - C) ** 2).sum(-1))
    k = D.argmin(1)
    return D[np.arange(len(P)), k], C[np.arange(len(P)), k]


def valido(P, V, tol=1e-9):
    din = dentro(P, V); db, _ = dist_borde(P, V)
    return din | (db <= tol)


def dmin(P):
    D = np.sqrt(((P[:, None] - P[None]) ** 2).sum(-1)); np.fill_diagonal(D, np.inf); return float(D.min())


def energia(z, d, V, n):
    P = z.reshape(n, 2)
    dif = P[:, None] - P[None]; D2 = (dif ** 2).sum(-1); np.fill_diagonal(D2, np.inf)
    viol = np.maximum(0, d * d - D2)
    E = (viol ** 2).sum() / 2
    G = (-4 * viol[..., None] * dif).sum(1) / 1  # dE/dP_i (pares contados dos veces → /2·2)
    fuera = ~dentro(P, V)
    if fuera.any():
        db, C = dist_borde(P[fuera], V)
        E += 10 * (d * d) * (db ** 2).sum()
        G[fuera] += 10 * (d * d) * 2 * (P[fuera] - C)
    return E, G.ravel()


def relajar(P, d, V, iters=300):
    n = len(P)
    r = minimize(energia, P.ravel(), args=(d, V, n), jac=True, method="L-BFGS-B", options={"maxiter": iters})
    return r.x.reshape(n, 2)


def proyectar(P, V):
    P = P.copy(); fuera = ~valido(P, V, 0)
    if fuera.any():
        _, C = dist_borde(P[fuera], V); P[fuera] = C
    return P


def pulir(P, V, tol_act=1.25):
    """SLSQP: max t con |pi − pj|² ≥ t² para pares cercanos y pertenencia linealizada por el borde más cercano
    para los puntos pegados al borde (restricciones de semiplano del lado interior)."""
    n = len(P); t0 = dmin(P)
    D = np.sqrt(((P[:, None] - P[None]) ** 2).sum(-1)); I, J = np.where(np.triu(D < tol_act * t0, 1))
    def f(z): return -z[-1]
    def gf(z): g = np.zeros_like(z); g[-1] = -1; return g
    def cpar(z):
        Q = z[:-1].reshape(n, 2); return ((Q[I] - Q[J]) ** 2).sum(1) - z[-1] ** 2
    def jpar(z):
        Q = z[:-1].reshape(n, 2); Jm = np.zeros((len(I), 2 * n + 1)); dd = Q[I] - Q[J]
        Jm[np.arange(len(I)), 2 * I] = 2 * dd[:, 0]; Jm[np.arange(len(I)), 2 * I + 1] = 2 * dd[:, 1]
        Jm[np.arange(len(I)), 2 * J] = -2 * dd[:, 0]; Jm[np.arange(len(I)), 2 * J + 1] = -2 * dd[:, 1]
        Jm[:, -1] = -2 * z[-1]; return Jm
    # semiplanos: para cada punto y cada arista cuya recta está a < tol_act·t0, el punto debe quedar del lado interior
    A = V; B = np.roll(V, -1, 0); area2 = np.sum(A[:, 0] * B[:, 1] - B[:, 0] * A[:, 1])
    nrm = np.stack([(B - A)[:, 1], -(B - A)[:, 0]], 1) * (1 if area2 < 0 else -1)  # normal hacia adentro
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)
    db = []
    for i in range(n):
        dseg, _ = dist_borde(P[i:i + 1], V)
        for e in range(len(V)):
            d_e, _ = dist_borde(P[i:i + 1], np.array([A[e], B[e], B[e]]))
            if d_e[0] < 0.6 * t0 and abs(d_e[0] - dseg[0]) < 0.6 * t0: db.append((i, e))
    if db:
        Ib = np.array([a for a, _ in db]); Eb = np.array([b for _, b in db])
    def cbor(z):
        Q = z[:-1].reshape(n, 2); return ((Q[Ib] - A[Eb]) * nrm[Eb]).sum(1)
    def jbor(z):
        Jm = np.zeros((len(Ib), 2 * n + 1)); Jm[np.arange(len(Ib)), 2 * Ib] = nrm[Eb, 0]; Jm[np.arange(len(Ib)), 2 * Ib + 1] = nrm[Eb, 1]; return Jm
    cons = [{"type": "ineq", "fun": cpar, "jac": jpar}]
    if db: cons.append({"type": "ineq", "fun": cbor, "jac": jbor})
    z0 = np.r_[P.ravel(), t0]
    r = minimize(f, z0, jac=gf, constraints=cons, method="SLSQP", options={"maxiter": 200, "ftol": 1e-12})
    Q = r.x[:-1].reshape(n, 2)
    Q = proyectar(Q, V)
    if valido(Q, V).all() and dmin(Q) > dmin(P): return Q
    return P


def busqueda(V, n, segundos, rng, P0=None, d0=None):
    """Reinicios: puntos al azar en el polígono, bisección sobre d con relajación por penalización; el mejor
    se pule con SLSQP. Devuelve (P, dmin)."""
    lo_x, hi_x = V[:, 0].min(), V[:, 0].max(); lo_y, hi_y = V[:, 1].min(), V[:, 1].max()
    def azar():
        Q = []
        while len(Q) < n:
            c = rng.uniform([lo_x, lo_y], [hi_x, hi_y], (4 * n, 2)); Q.extend(c[dentro(c, V)])
        return np.array(Q[:n])
    area = 0.5 * abs(np.sum(V[:, 0] * np.roll(V[:, 1], -1) - np.roll(V[:, 0], -1) * V[:, 1]))
    dhex = np.sqrt(2 * area / (np.sqrt(3) * n))
    mejor, vm = None, -1.0
    if P0 is not None: mejor, vm = P0.copy(), dmin(P0)
    t0 = time.time()
    while time.time() - t0 < segundos:
        P = azar() if (mejor is None or rng.random() < 0.6) else mejor + rng.normal(0, 0.15 * vm, (n, 2))
        d = (vm if vm > 0 else 0.8 * dhex) * rng.uniform(0.97, 1.03)
        for _ in range(12):
            P = relajar(P, d, V); Q = proyectar(P, V); dq = dmin(Q)
            if dq > vm: mejor, vm = Q.copy(), dq
            d = max(d, dq) * 1.01 if dq > 0.995 * d else d * 0.995
        Q = pulir(mejor, V); vq = dmin(Q)
        if vq > vm: mejor, vm = Q, vq
    return mejor, vm
