"""G01: dos sensores con respuestas no lineales distintas a la misma magnitud."""
import json, os
import numpy as np
DIR = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G01/publico"

def main():
    seed = int(open(os.path.join(DIR, "semilla.txt")).read().strip())
    rng = np.random.default_rng(seed)
    a1 = rng.uniform(2.0, 4.0); a2 = rng.uniform(8.0, 15.0)
    b1 = rng.uniform(0.8, 1.5); b2 = rng.uniform(12.0, 35.0)
    sA, sB = 0.004, 0.004  # ruido relativo
    fA = lambda y: a1 * np.log1p(y / a2)
    fB = lambda y: b1 * y / (1 + y / b2)
    # patrones
    yp = np.array([0.5, 0.7, 0.9, 1.2, 1.5, 2.0])
    sP = 0.02  # los patrones se leyeron con un procedimiento más ruidoso
    rAp = fA(yp) * (1 + sP * rng.standard_normal(6))
    rBp = fB(yp) * (1 + sP * rng.standard_normal(6))
    # muestras
    n = 44
    ys = np.exp(rng.uniform(np.log(0.4), np.log(160.0), n))
    rAs = fA(ys) * (1 + sA * rng.standard_normal(n))
    rBs = fB(ys) * (1 + sB * rng.standard_normal(n))
    ids = ["m%02d" % (i + 1) for i in range(n)]
    obj = [ids[i] for i in range(n) if ys[i] > 15.0]
    os.makedirs(PUB, exist_ok=True)
    with open(os.path.join(PUB, "patrones.csv"), "w") as f:
        f.write("y,lectura_A,lectura_B\n")
        for i in range(6): f.write("%.3f,%.5f,%.5f\n" % (yp[i], rAp[i], rBp[i]))
    with open(os.path.join(PUB, "muestras.csv"), "w") as f:
        f.write("id,lectura_A,lectura_B\n")
        for i in range(n): f.write("%s,%.5f,%.5f\n" % (ids[i], rAs[i], rBs[i]))
    with open(os.path.join(PUB, "objetivo.csv"), "w") as f:
        f.write("id\n"); [f.write(k + "\n") for k in obj]
    json.dump({"a1": a1, "a2": a2, "b1": b1, "b2": b2, "sA": sA, "sB": sB, "sP": sP, "n": n},
              open(os.path.join(DIR, "parametros.json"), "w"), indent=1)
    json.dump({k: float(ys[ids.index(k)]) for k in obj}, open(os.path.join(DIR, "verdad.json"), "w"), indent=1)
    json.dump({ids[i]: float(ys[i]) for i in range(n)}, open(os.path.join(DIR, "y_todas.json"), "w"), indent=1)
    if not os.path.exists(os.path.join(DIR, "config_verif.json")):
        json.dump({"s": 0.15}, open(os.path.join(DIR, "config_verif.json"), "w"))
    print("objetivos:", len(obj))

if __name__ == "__main__":
    main()
