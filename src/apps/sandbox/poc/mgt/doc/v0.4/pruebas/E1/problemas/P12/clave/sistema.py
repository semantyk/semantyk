"""Modelo oculto de M06 (solo clave). U: separación entre llegadas consecutivas a carga 1 (media 1);
V: duración de proceso (media 1). A carga rho las separaciones son U/rho. Servidor único, orden de
llegada; la espera media se obtiene con la recurrencia de Lindley."""
import numpy as np


def generador(dist):
    f, t = dist["familia"], dist["parametro"]
    if f == "erlang":
        return lambda rng, n: rng.gamma(t, 1.0 / t, n)
    if f == "lognormal":
        return lambda rng, n: rng.lognormal(-t * t / 2, t, n)
    if f == "mezcla":             # dos modos lognormales: prob pi de media m2, resto de media m1 (media total 1)
        pi, m2, sg = t["pi"], t["m2"], t["sigma"]
        m1 = (1 - pi * m2) / (1 - pi)
        def g(rng, n):
            return np.where(rng.random(n) < pi, m2, m1) * rng.lognormal(-sg * sg / 2, sg, n)
        return g
    raise ValueError(f)


def espera_media(genU, genV, rho, n, rng, bloque=2_000_000, calentamiento=0):
    """Media de W_n con W_1 = 0 y W_{n+1} = max(0, W_n + V_n − U_{n+1}/rho), vectorizada por bloques:
    dentro de un bloque, W_j = s_j − min(−w0, min_{i≤j} s_i), con s las sumas parciales de V − U/rho."""
    total, cuenta, w0, hechos = 0.0, 0, 0.0, 0
    while hechos < n + calentamiento:
        m = min(bloque, n + calentamiento - hechos)
        x = genV(rng, m) - genU(rng, m) / rho
        s = np.cumsum(x)
        w = s - np.minimum(-w0, np.minimum.accumulate(s))
        prev = np.concatenate(([w0], w[:-1]))   # espera de cada unidad del bloque
        ini = max(0, calentamiento - hechos)
        total += prev[ini:].sum(); cuenta += m - ini
        w0 = w[-1]; hechos += m
    return total / cuenta
