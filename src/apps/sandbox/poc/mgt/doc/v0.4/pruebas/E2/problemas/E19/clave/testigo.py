"""Búsqueda testigo de E19: TabuCol con reducción sucesiva de k, 4 procesos (dos parten de la mejor coloración
guardada, dos de DSATUR). Al final, si el mejor k supera la cota de clique, intenta k − 1 con SAT (pysat,
con la clique máxima fijada) durante un tiempo limitado. Uso: python3 testigo.py <segundos> [seg_sat]."""
import os, sys, json
import numpy as np
from multiprocessing import Pool
from col import vecinos, dsatur, reducir
from generar import leer

AQUI = os.path.dirname(os.path.abspath(__file__))


def datos():
    n, E, F = leer(AQUI); P = [tuple(map(int, x)) for x in E] + [tuple(map(int, x)) for x in F]
    return n, P, vecinos(n, P)


def trabajador(args):
    secs, seed, c0 = args
    n, P, N = datos()
    c = np.array(c0) if c0 is not None else dsatur(N)
    m = reducir(N, c, secs, np.random.default_rng(seed))
    return len(set(m.tolist())), m.tolist()


def sat(n, P, k, segundos):
    import networkx as nx
    from pysat.solvers import Glucose4
    from threading import Timer
    G = nx.Graph(); G.add_edges_from(P); Q = max(nx.find_cliques(G), key=len)
    if len(Q) > k: return "UNSAT_clique", None
    x = lambda v, c: v * k + c + 1
    s = Glucose4()
    for v in range(n): s.add_clause([x(v, c) for c in range(k)])
    for a, b in P:
        for c in range(k): s.add_clause([-x(a, c), -x(b, c)])
    for i, v in enumerate(Q): s.add_clause([x(v, i)])
    t = Timer(segundos, lambda: s.interrupt()); t.start()
    r = s.solve_limited(expect_interrupt=True); t.cancel()
    if r is True:
        M = set(l for l in s.get_model() if l > 0)
        return "SAT", [next(c for c in range(k) if x(v, c) in M) for v in range(n)]
    return ("UNSAT" if r is False else "INDET"), None


def main():
    secs = float(sys.argv[1]); seg_sat = float(sys.argv[2]) if len(sys.argv) > 2 else 0
    ref = json.load(open(os.path.join(AQUI, "referencias.json"))); tj = os.path.join(AQUI, "testigo.json")
    c0 = json.load(open(tj))["color"] if os.path.exists(tj) else None
    seeds = np.random.SeedSequence().generate_state(4)
    with Pool(4) as p:
        res = p.map(trabajador, [(secs, int(seeds[i]), c0 if i < 2 else None) for i in range(4)])
    res.sort(key=lambda r: r[0]); print("resultados", [r[0] for r in res])
    k, c = res[0]
    if seg_sat > 0:
        n, P, N = datos(); est, cc = sat(n, P, k - 1, seg_sat); print("SAT con k =", k - 1, ":", est)
        if est == "SAT": k, c = k - 1, cc
        if est.startswith("UNSAT"): ref["optimo_probado"] = True
    if ref["v_testigo"] is None or k < ref["v_testigo"]:
        ref["v_testigo"] = int(k); ref["nota"] = "v_testigo: TabuCol con reducción de k, 4 procesos, varias rondas (+ SAT)"
        json.dump({"color": [int(t) for t in c]}, open(tj, "w")); print("nuevo v_testigo", k)
    else:
        print("sin mejora; v_testigo =", ref["v_testigo"])
    json.dump(ref, open(os.path.join(AQUI, "referencias.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
