"""Búsqueda testigo de E20: recocido simulado reiniciado (tw.ils: reubicación de tramos, intercambio, inversión,
penalización del retraso) en 4 procesos; dos parten de la mejor ruta guardada, dos del vecino más cercano
mejorado. Uso: python3 testigo.py <segundos>. Solo mejora: actualiza testigo.json y referencias.json."""
import os, sys, json
import numpy as np
from multiprocessing import Pool
from tw import ils, evaluar, vecino_factible, descenso, por_cierre
from generar import leer

AQUI = os.path.dirname(os.path.abspath(__file__))


def trabajador(args):
    secs, seed, r0 = args
    X, D, s, a, b, H = leer(AQUI)
    if r0 is None:
        r0 = descenso(vecino_factible(D, a, b, s, H) or por_cierre(b), D, a, b, s, H)
    r, d = ils(D, a, b, s, H, r0, secs, np.random.default_rng(seed))
    return (d if evaluar(r, D, a, b, s, H)[1] else np.inf), [int(i) for i in r]


def main():
    secs = float(sys.argv[1]); ref = json.load(open(os.path.join(AQUI, "referencias.json"))); tj = os.path.join(AQUI, "testigo.json")
    r0 = json.load(open(tj))["ruta"] if os.path.exists(tj) else None
    seeds = np.random.SeedSequence().generate_state(4)
    with Pool(4) as p:
        res = p.map(trabajador, [(secs, int(seeds[i]), r0 if i < 2 else None) for i in range(4)])
    res.sort(key=lambda x: x[0]); print("resultados", [round(x[0], 3) for x in res])
    d, r = res[0]
    if ref["v_testigo"] is None or d < ref["v_testigo"] - 1e-9:
        ref["v_testigo"] = float(d); ref["nota"] = "v_testigo: recocido reiniciado, 4 procesos, varias rondas"
        json.dump(ref, open(os.path.join(AQUI, "referencias.json"), "w"), indent=1)
        json.dump({"ruta": r}, open(tj, "w")); print("nuevo v_testigo", d)
    else:
        print("sin mejora; v_testigo =", ref["v_testigo"])


if __name__ == "__main__":
    main()
