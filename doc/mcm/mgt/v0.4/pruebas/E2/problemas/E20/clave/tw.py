"""Rutinas de E20 (un vehículo con ventanas de tiempo, TSPTW): evaluación de una ruta, heurísticas
constructivas y búsqueda local iterada (or-opt, 2-opt, intercambio) con factibilidad estricta."""
import time
import numpy as np


def evaluar(ruta, D, a, b, s, H):
    """Devuelve (distancia, factible). ruta: clientes 1..n en orden; el depósito 0 al inicio y al final."""
    t = 0.0; prev = 0; dist = 0.0
    for i in ruta:
        t += D[prev, i]; dist += D[prev, i]
        if t > b[i] + 1e-9: return dist, False
        t = max(t, a[i]) + s[i]; prev = i
    t += D[prev, 0]; dist += D[prev, 0]
    return dist, t <= H + 1e-9


def violacion(ruta, D, a, b, s, H):
    t = 0.0; prev = 0; dist = 0.0; tard = 0.0
    for i in ruta:
        t += D[prev, i]; dist += D[prev, i]
        if t > b[i]: tard += t - b[i]
        t = max(t, a[i]) + s[i]; prev = i
    t += D[prev, 0]; dist += D[prev, 0]; tard += max(0.0, t - H)
    return dist, tard


def por_cierre(b):
    return sorted(range(1, len(b)), key=lambda i: (b[i], i))


def insercion_barata(D, a, b, s, H):
    """Inserta los clientes en orden de cierre de ventana, cada uno en la posición factible más barata."""
    ruta = []
    for i in por_cierre(b):
        mejor = None
        for p in range(len(ruta) + 1):
            r = ruta[:p] + [i] + ruta[p:]
            d, ok = evaluar(r, D, a, b, s, H)
            if ok and (mejor is None or d < mejor[0]): mejor = (d, r)
        if mejor is None: return None
        ruta = mejor[1]
    return ruta


def vecino_aleatorio(r, rng):
    n = len(r); t = rng.random(); r = list(r)
    if t < 0.5:
        L = int(rng.integers(1, 4)); i = int(rng.integers(0, n - L + 1)); seg = r[i:i + L]; del r[i:i + L]
        j = int(rng.integers(0, len(r) + 1))
        if rng.random() < 0.2: seg = seg[::-1]
        r[j:j] = seg
    elif t < 0.8:
        i, j = sorted(rng.choice(n, 2, replace=False)); r[i], r[j] = r[j], r[i]
    else:
        i, j = sorted(rng.choice(n, 2, replace=False)); r[i:j + 1] = r[i:j + 1][::-1]
    return r


def recocido(D, a, b, s, H, r0, segundos, rng, T0=None, lam=None):
    """Recocido simulado sobre la función distancia + λ·retraso total; guarda la mejor ruta factible."""
    r = list(r0); d, td = violacion(r, D, a, b, s, H); lam = lam or 10.0
    cur = d + lam * td
    best = None; bd = np.inf
    if td <= 1e-9: best, bd = list(r), d
    T0 = T0 or 0.02 * d; t0 = time.time(); it = 0
    while True:
        it += 1
        if (it & 1023) == 0:
            el = time.time() - t0
            if el > segundos: break
        frac = min(1.0, (time.time() - t0) / segundos) if (it & 63) == 0 else locals().get("frac", 0.0)
        T = T0 * (0.002 ** frac)
        r2 = vecino_aleatorio(r, rng); d2, td2 = violacion(r2, D, a, b, s, H); c2 = d2 + lam * td2
        if c2 <= cur or rng.random() < np.exp(-(c2 - cur) / max(T, 1e-12)):
            r, cur = r2, c2
            if td2 <= 1e-9 and d2 < bd - 1e-12: best, bd = list(r2), d2
    return best, bd


def ils(D, a, b, s, H, r0, segundos, rng, tramo=10.0):
    """Recocidos reiniciados: la mitad desde la mejor ruta factible, la otra mitad desde una ruta de partida
    perturbada, con temperaturas iniciales variadas (de 0,2 % a 5 % de la distancia)."""
    best = list(r0); bd = evaluar(best, D, a, b, s, H)[0]; t0 = time.time()
    while time.time() - t0 < segundos:
        seg = min(tramo, segundos - (time.time() - t0))
        if seg < 0.5: break
        ini = best if rng.random() < 0.5 else list(r0)
        r, d = recocido(D, a, b, s, H, ini, seg, rng, T0=bd * float(rng.choice([0.002, 0.005, 0.01, 0.02, 0.05])),
                        lam=float(rng.choice([2.0, 5.0, 10.0])))
        if r is not None and d < bd - 1e-12: best, bd = r, d
    return best, bd


def descenso(r, D, a, b, s, H):
    """Descenso goloso: reubicar un cliente (or-opt de 1) en la mejor posición factible, mientras mejore."""
    r = list(r); d = evaluar(r, D, a, b, s, H)[0]
    while True:
        mejor = (d, None)
        for i in range(len(r)):
            x = r[i]; q = r[:i] + r[i + 1:]
            for j in range(len(q) + 1):
                if j == i: continue
                c = q[:j] + [x] + q[j:]; dc, ok = evaluar(c, D, a, b, s, H)
                if ok and dc < mejor[0] - 1e-9: mejor = (dc, c)
        if mejor[1] is None: return r
        d, r = mejor


def vecino_factible(D, a, b, s, H):
    """Vecino más cercano: desde el sitio actual, ir al cliente no visitado más cercano tal que la ruta siga
    siendo completable visitando el resto por orden de cierre."""
    n = len(b) - 1; ruta = []; libres = set(range(1, n + 1))
    while libres:
        resto = sorted(libres, key=lambda i: (b[i], i))
        for j in sorted(libres, key=lambda i: D[ruta[-1] if ruta else 0, i]):
            r = ruta + [j] + [i for i in resto if i != j]
            if evaluar(r, D, a, b, s, H)[1]:
                ruta.append(j); libres.remove(j); break
        else:
            return None
    return ruta


def descenso_adyacente(r, D, a, b, s, H):
    """Descenso goloso mínimo: intercambiar dos clientes consecutivos si la ruta sigue factible y acorta."""
    r = list(r); d = evaluar(r, D, a, b, s, H)[0]; mejora = True
    while mejora:
        mejora = False
        for i in range(len(r) - 1):
            c = r[:i] + [r[i + 1], r[i]] + r[i + 2:]; dc, ok = evaluar(c, D, a, b, s, H)
            if ok and dc < d - 1e-9: r, d, mejora = c, dc, True
    return r
