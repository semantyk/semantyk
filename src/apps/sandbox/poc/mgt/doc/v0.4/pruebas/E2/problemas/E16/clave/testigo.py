"""Búsqueda testigo de E16: tabú iterado con perturbaciones que voltean comunidades completas (usa la
estructura oculta, comunidades.csv), 4 procesos. Uso: python3 testigo.py <segundos>. Solo mejora:
actualiza testigo.json y referencias.json si encuentra un corte mejor que el guardado."""
import os, sys, json, time
import numpy as np
from multiprocessing import Pool

AQUI = os.path.dirname(os.path.abspath(__file__))


def cargar():
    A = np.loadtxt(os.path.join(AQUI, "aristas.csv"), delimiter=",", skiprows=1, dtype=np.int64)
    n = int(A[:, :2].max()) + 1
    W = np.zeros((n, n)); W[A[:, 0], A[:, 1]] = A[:, 2]; W[A[:, 1], A[:, 0]] = A[:, 2]
    com = np.loadtxt(os.path.join(AQUI, "comunidades.csv"), delimiter=",", skiprows=1, dtype=int)[:, 1]
    return W, com


def tabu(W, s, iters, rng, ten):
    n = len(W); h = W @ s; cur = (W.sum() - s @ h) / 4; bv = cur; best = s.copy(); tl = np.zeros(n, int)
    for it in range(iters):
        g = s * h
        v = int(np.argmax(np.where(tl > it, -1e18, g)))
        j = int(np.argmax(g))
        if cur + g[j] > bv: v = j
        cur += g[v]; s[v] *= -1; h += 2 * s[v] * W[v]; tl[v] = it + ten + rng.integers(0, ten)
        if cur > bv: bv = cur; best = s.copy()
    return best, bv


def trabajador(args):
    secs, seed, inicio = args
    W, com = cargar(); rng = np.random.default_rng(seed); n = len(W); k = com.max() + 1
    if inicio is None:
        s = rng.choice([-1.0, 1.0], n)
    else:
        s = 2.0 * np.array(inicio) - 1
    best, bv = tabu(W, s.copy(), 30000, rng, 30)
    t0 = time.time()
    while time.time() - t0 < secs:
        s = best.copy(); r = rng.random()
        if r < 0.6:
            for c in rng.choice(k, int(rng.integers(1, 5)), replace=False): s[com == c] *= -1
        else:
            s[rng.choice(n, int(0.05 * n), replace=False)] *= -1
        b2, v2 = tabu(W, s, int(rng.integers(10000, 40000)), rng, 20 + int(rng.integers(0, 30)))
        if v2 >= bv: best, bv = b2, v2
    return bv, ((best + 1) // 2).astype(int).tolist()


def main():
    secs = float(sys.argv[1])
    ref = json.load(open(os.path.join(AQUI, "referencias.json")))
    tj = os.path.join(AQUI, "testigo.json")
    prev = json.load(open(tj))["lado"] if os.path.exists(tj) else None
    seeds = np.random.SeedSequence().generate_state(4)
    tareas = [(secs, int(seeds[i]), prev if (prev is not None and i < 2) else None) for i in range(4)]
    with Pool(4) as p:
        res = p.map(trabajador, tareas)
    res.sort(key=lambda r: -r[0])
    print("resultados", [r[0] for r in res])
    bv, lado = res[0]
    if ref["v_testigo"] is None or bv > ref["v_testigo"]:
        ref["v_testigo"] = int(bv); ref["nota"] = "v_testigo: tabú iterado con volteos de comunidades ocultas, 4 procesos"
        json.dump(ref, open(os.path.join(AQUI, "referencias.json"), "w"), indent=1)
        json.dump({"lado": lado}, open(tj, "w"))
        print("nuevo v_testigo", bv)
    else:
        print("sin mejora; v_testigo =", ref["v_testigo"])


if __name__ == "__main__":
    main()
