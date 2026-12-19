"""Herramientas de la clave de E21: proyecciones y reconstrucción de referencia (pública en principio):
MILP que exige las proyecciones exactas y minimiza el perímetro (número de pares 4-vecinos distintos)."""
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix


def etiquetas(N):
    ii, jj = np.mgrid[0:N, 0:N]
    return [ii.ravel(), jj.ravel(), (ii - jj).ravel() + (N - 1)]


def proyectar(img):
    N = img.shape[0]
    return [np.bincount(L, weights=img.ravel().astype(float), minlength=m).astype(int)
            for L, m in zip(etiquetas(N), (N, N, 2 * N - 1))]


def retroproyeccion(meds, N):
    bp = np.zeros(N * N)
    for L, m in zip(etiquetas(N), meds):
        cnt = np.bincount(L)
        bp += np.asarray(m, float)[L] / cnt[L]
    n = int(round(np.sum(meds[0])))
    thr = np.sort(bp)[::-1][n - 1]
    return (bp >= thr).reshape(N, N)


def min_perimetro(meds, N, limite=60):
    nv = N * N
    edges = [(i * N + j, (i + 1) * N + j) for i in range(N - 1) for j in range(N)] + \
            [(i * N + j, i * N + j + 1) for i in range(N) for j in range(N - 1)]
    ne = len(edges)
    R, C, V, lb, ub = [], [], [], [], []
    r = 0
    for L, m in zip(etiquetas(N), meds):
        for val, mm in enumerate(m):
            idx = np.where(L == val)[0]
            R += [r] * len(idx); C += list(idx); V += [1] * len(idx)
            lb.append(mm); ub.append(mm); r += 1
    for e, (a, b) in enumerate(edges):
        R += [r, r, r]; C += [nv + e, a, b]; V += [1, -1, 1]; lb.append(0); ub.append(np.inf); r += 1
        R += [r, r, r]; C += [nv + e, a, b]; V += [1, 1, -1]; lb.append(0); ub.append(np.inf); r += 1
    A = coo_matrix((V, (R, C)), shape=(r, nv + ne)).tocsr()
    res = milp(np.r_[np.zeros(nv), np.ones(ne)], constraints=LinearConstraint(A, lb, ub),
               integrality=np.r_[np.ones(nv), np.zeros(ne)], bounds=Bounds(0, 1),
               options={"time_limit": limite})
    if res.x is None:
        return None
    return res.x[:nv].reshape(N, N) > 0.5
