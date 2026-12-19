"""Rutinas de E17 (RCPSP): esquema serial de generación (SGS), justificación hacia atrás/adelante (FBI),
órdenes por prioridad y un algoritmo genético de listas de actividades. Solo numpy."""
import heapq, time
import numpy as np


def sucesores(pred):
    S = [[] for _ in pred]
    for j, P in enumerate(pred):
        for p in P: S[p].append(j)
    return S


def sgs(orden, d, r, R, pred, T=None):
    n = len(d); T = T or int(d.sum()) + 1
    uso = np.zeros((T, len(R)), dtype=np.int64); S = np.zeros(n, dtype=np.int64)
    for j in orden:
        t = max([S[p] + d[p] for p in pred[j]], default=0)
        if d[j] > 0:
            while True:
                malo = np.where(((uso[t:t + d[j]] + r[j]) > R).any(1))[0]
                if len(malo) == 0: break
                t = t + malo[-1] + 1
            uso[t:t + d[j]] += r[j]
        S[j] = t
    return S


def duracion(S, d):
    return int((S + d).max())


def orden_prioridad(pred, clave):
    n = len(pred); cnt = [len(p) for p in pred]; Su = sucesores(pred)
    h = [(clave[j], j) for j in range(n) if cnt[j] == 0]; heapq.heapify(h); orden = []
    while h:
        _, j = heapq.heappop(h); orden.append(j)
        for s in Su[j]:
            cnt[s] -= 1
            if cnt[s] == 0: heapq.heappush(h, (clave[s], s))
    return orden


def lft(d, pred):
    n = len(d); Su = sucesores(pred); orden = orden_prioridad(pred, list(range(n)))
    es = np.zeros(n, dtype=np.int64)
    for j in orden: es[j] = max([es[p] + d[p] for p in pred[j]], default=0)
    H = int((es + d).max()); lf = np.full(n, H)
    for j in reversed(orden): lf[j] = min([lf[s] - d[s] for s in Su[j]], default=H)
    return lf


def fbi(S, d, r, R, pred, succ):
    T = int(d.sum()) + 1; F = S + d
    Sb = sgs(sorted(range(len(d)), key=lambda j: -F[j]), d, r, R, succ, T)
    S1 = duracion(Sb, d) - (Sb + d)
    return sgs(sorted(range(len(d)), key=lambda j: S1[j]), d, r, R, pred, T)


def decodificar(orden, d, r, R, pred, succ, pases=2):
    S = sgs(orden, d, r, R, pred); m = duracion(S, d)
    for _ in range(pases):
        S2 = fbi(S, d, r, R, pred, succ); m2 = duracion(S2, d)
        if m2 < m: S, m = S2, m2
        else: break
    return S, m


def factible_orden(orden, pred):
    pos = {j: i for i, j in enumerate(orden)}
    return all(pos[p] < pos[j] for j in range(len(pred)) for p in pred[j])


def genetico(d, r, R, pred, segundos, rng, pob=40, semillas=()):
    """AG de listas de actividades: cruce de un punto (Hartmann), mutación por desplazamiento factible,
    decodificación SGS serial + FBI; reinicio parcial si se estanca."""
    n = len(d); succ = sucesores(pred); lf = lft(d, pred)
    def aleatorio():
        return orden_prioridad(pred, lf + rng.random(n) * rng.integers(1, 30))
    def evaluar(o):
        S, m = decodificar(o, d, r, R, pred, succ)
        return (m, o, S)
    P = [evaluar(list(o)) for o in semillas] + [evaluar(aleatorio()) for _ in range(pob)]
    P.sort(key=lambda x: x[0]); P = P[:pob]; mejor = P[0]; t0 = time.time(); estanc = 0
    while time.time() - t0 < segundos:
        hijos = []
        for _ in range(pob // 2):
            a, b = P[int(rng.integers(0, pob // 2))][1], P[int(rng.integers(0, pob))][1]
            c = int(rng.integers(1, n)); pref = a[:c]; ps = set(pref)
            h = pref + [x for x in b if x not in ps]
            # mutación: mover una actividad a otra posición factible
            for _ in range(int(rng.integers(0, 3))):
                i = int(rng.integers(0, n)); j = h.pop(i)
                pos = {x: k for k, x in enumerate(h)}
                lo = max([pos[p] + 1 for p in pred[j]], default=0)
                hi = min([pos[s] for s in succ[j]], default=len(h))
                h.insert(int(rng.integers(lo, hi + 1)), j)
            # lista a partir del calendario obtenido (los inicios dan un orden mejor)
            m, o, S = evaluar(h)
            hijos.append((m, sorted(range(n), key=lambda x: S[x]), S))
        P = sorted(P + hijos, key=lambda x: x[0])
        vistos = set(); Q = []
        for x in P:
            k = tuple(x[1])
            if k not in vistos: vistos.add(k); Q.append(x)
        P = Q[:pob]
        if P[0][0] < mejor[0]: mejor = P[0]; estanc = 0
        else: estanc += 1
        if estanc > 60:
            P = P[:pob // 4] + [evaluar(aleatorio()) for _ in range(pob - pob // 4)]; P.sort(key=lambda x: x[0]); estanc = 0
    return mejor[2], mejor[0]
