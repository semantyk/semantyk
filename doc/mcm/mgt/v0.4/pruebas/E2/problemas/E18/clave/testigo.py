"""Búsqueda testigo de E18: reinicios múltiples con relajación por penalización + bisección y pulido SLSQP
(geom.busqueda), 4 procesos; dos parten de la mejor solución guardada. Uso: python3 testigo.py <segundos>.
Solo mejora: actualiza testigo.json y referencias.json."""
import os, sys, json
import numpy as np
from multiprocessing import Pool
from geom import busqueda, valido, dmin

AQUI = os.path.dirname(os.path.abspath(__file__))


def trabajador(args):
    secs, seed, P0 = args
    V = np.loadtxt(os.path.join(AQUI, "poligono.csv"), delimiter=",", skiprows=1)
    n = json.load(open(os.path.join(AQUI, "referencias.json")))["n"]
    P, v = busqueda(V, n, secs, np.random.default_rng(seed), None if P0 is None else np.array(P0))
    return (v if valido(P, V).all() else -1), P.tolist()


def main():
    secs = float(sys.argv[1]); ref = json.load(open(os.path.join(AQUI, "referencias.json"))); tj = os.path.join(AQUI, "testigo.json")
    P0 = json.load(open(tj))["puntos"] if os.path.exists(tj) else None
    seeds = np.random.SeedSequence().generate_state(4)
    with Pool(4) as p:
        res = p.map(trabajador, [(secs, int(seeds[i]), P0 if i < 2 else None) for i in range(4)])
    res.sort(key=lambda x: -x[0]); print("resultados", [round(x[0], 6) for x in res])
    v, P = res[0]
    if ref["v_testigo"] is None or v > ref["v_testigo"]:
        ref["v_testigo"] = float(v); ref["nota"] = "v_testigo: reinicios con penalización + bisección + SLSQP, 4 procesos, varias rondas"
        json.dump(ref, open(os.path.join(AQUI, "referencias.json"), "w"), indent=1)
        json.dump({"puntos": P}, open(tj, "w")); print("nuevo v_testigo", v)
    else:
        print("sin mejora; v_testigo =", ref["v_testigo"])


if __name__ == "__main__":
    main()
