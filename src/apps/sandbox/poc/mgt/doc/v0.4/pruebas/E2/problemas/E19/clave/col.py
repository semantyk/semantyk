"""Rutinas de E19: coloración golosa (primer ajuste), DSATUR, Welsh-Powell y TabuCol (k fijo, bajando k)."""
import time
import numpy as np


def vecinos(n, pares):
    N = [[] for _ in range(n)]
    for a, b in pares: N[a].append(b); N[b].append(a)
    return [np.array(sorted(set(x)), dtype=int) for x in N]


def primer_ajuste(N, orden):
    c = -np.ones(len(N), dtype=int)
    for v in orden:
        usados = set(c[N[v]].tolist()); k = 0
        while k in usados: k += 1
        c[v] = k
    return c


def dsatur(N):
    n = len(N); c = -np.ones(n, dtype=int); sat = [set() for _ in range(n)]; deg = np.array([len(x) for x in N])
    for _ in range(n):
        cand = [v for v in range(n) if c[v] < 0]
        v = max(cand, key=lambda u: (len(sat[u]), deg[u], -u))
        k = 0
        while k in sat[v]: k += 1
        c[v] = k
        for u in N[v]: sat[u].add(k)
    return c


def tabucol(N, k, c0, iters, rng, segundos=None):
    """Minimiza conflictos con k colores. Devuelve (c, conflictos)."""
    n = len(N); c = np.where(c0 >= k, rng.integers(0, k, n), c0).copy()
    M = np.zeros((n, k), dtype=np.int64)
    for v in range(n):
        np.add.at(M[v], c[N[v]], 1)
    f = int(sum(M[v, c[v]] for v in range(n)) // 2); best = f; bc = c.copy()
    tabu = np.zeros((n, k), dtype=np.int64); t0 = time.time()
    for it in range(iters):
        if f == 0: break
        if segundos and (it & 255) == 0 and time.time() - t0 > segundos: break
        conf = np.where(M[np.arange(n), c] > 0)[0]
        if len(conf) == 0: break
        D = M[conf] - M[conf, c[conf]][:, None]
        D[np.arange(len(conf)), c[conf]] = 10 ** 9
        tab = tabu[conf] > it
        Dn = np.where(tab & ~((f + D) < best), 10 ** 9, D)
        mn = Dn.min()
        if mn >= 10 ** 9: continue
        ii, jj = np.where(Dn == mn); r = int(rng.integers(0, len(ii)))
        v = conf[ii[r]]; newc = int(jj[r]); old = c[v]
        c[v] = newc; f += int(mn)
        M[N[v], old] -= 1; M[N[v], newc] += 1
        tabu[v, old] = it + int(0.6 * len(conf)) + int(rng.integers(0, 10))
        if f < best: best = f; bc = c.copy()
    return bc, best


def reducir(N, c, segundos, rng, iters_k=10 ** 9):
    """Desde una coloración válida c, intenta k = colores − 1 sucesivamente con TabuCol (reiniciando desde la
    mejor coloración válida si se agota un tramo) hasta agotar el tiempo."""
    t0 = time.time(); mejor = c.copy()
    while time.time() - t0 < segundos:
        k = len(set(mejor.tolist())) - 1
        cols, cnt = np.unique(mejor, return_counts=True); mapa = {cc: i for i, cc in enumerate(cols[np.argsort(-cnt)])}
        c0 = np.array([mapa[x] for x in mejor])
        tramo = min(segundos - (time.time() - t0), max(5.0, segundos / 6))
        cb, f = tabucol(N, k, c0, iters_k, rng, segundos=max(0.5, tramo))
        if f == 0: mejor = cb
    return mejor
