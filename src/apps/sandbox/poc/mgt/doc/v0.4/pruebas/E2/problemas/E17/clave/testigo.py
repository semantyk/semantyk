"""Búsqueda testigo de E17: algoritmo genético de listas de actividades con SGS serial + FBI (rcpsp.genetico),
4 procesos independientes; dos de ellos parten de la mejor solución guardada. Uso: python3 testigo.py <segundos>.
Solo mejora: actualiza testigo.json y referencias.json si encuentra una duración menor."""
import os, sys, json
import numpy as np
from multiprocessing import Pool
from rcpsp import genetico, duracion
from generar import leer

AQUI = os.path.dirname(os.path.abspath(__file__))


def trabajador(args):
    secs, seed, sem = args
    d, r, R, pred = leer(AQUI)
    pob = [40, 80, 60, 120][seed % 4]
    S, m = genetico(d, r, R, pred, secs, np.random.default_rng(seed), pob=pob, semillas=sem)
    return m, [int(t) for t in S]


def main():
    secs = float(sys.argv[1])
    ref = json.load(open(os.path.join(AQUI, "referencias.json"))); tj = os.path.join(AQUI, "testigo.json")
    sem = []
    if os.path.exists(tj):
        S0 = json.load(open(tj))["inicio"]; sem = [sorted(range(len(S0)), key=lambda j: S0[j])]
    seeds = np.random.SeedSequence().generate_state(4)
    with Pool(4) as p:
        res = p.map(trabajador, [(secs, int(seeds[i]), sem if i < 2 else []) for i in range(4)])
    res.sort(key=lambda x: x[0]); print("resultados", [x[0] for x in res])
    m, S = res[0]
    if ref["v_testigo"] is None or m < ref["v_testigo"]:
        ref["v_testigo"] = int(m); ref["nota"] = "v_testigo: AG de listas de actividades + FBI, 4 procesos, varias rondas"
        json.dump(ref, open(os.path.join(AQUI, "referencias.json"), "w"), indent=1)
        json.dump({"inicio": S}, open(tj, "w")); print("nuevo v_testigo", m)
    else:
        print("sin mejora; v_testigo =", ref["v_testigo"])


if __name__ == "__main__":
    main()
