"""G03: inverso — parámetros de una escalera RC desde respuesta al escalón y módulo de impedancia."""
import json, os, sys
import numpy as np
DIR = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, DIR)
from modelo import Z, escalon
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G03/publico"

def main():
    seed = int(open(os.path.join(DIR, "semilla.txt")).read().strip())
    rng = np.random.default_rng(seed)
    R1 = rng.uniform(1.0, 3.0); C1 = rng.uniform(0.5, 2.0)
    R2 = rng.uniform(3.0, 10.0); C2 = rng.uniform(2.0, 8.0)
    rs = rng.uniform(0.75, 1.2) * R1          # resistencia de cables y contactos del analizador
    g = rng.uniform(0.6, 1.6)                # ganancia del amplificador del registro temporal
    a = R1 * C1 * R2 * C2; b = R1 * C1 + R2 * C2 + R1 * C2
    tau_lento = 2 * a / (b - np.sqrt(b * b - 4 * a))
    t = np.linspace(0, 5 * tau_lento, 61)
    v = escalon(t, R1, C1, R2, C2, g) + 0.003 * g * rng.standard_normal(len(t))
    f = np.exp(np.linspace(np.log(0.5), np.log(2.0e4), 18))
    zm = np.abs(Z(f, R1, C1, R2, C2, rs)) * np.exp(0.01 * rng.standard_normal(len(f)))
    os.makedirs(PUB, exist_ok=True)
    with open(os.path.join(PUB, "escalon.csv"), "w") as fh:
        fh.write("t_ms,lectura\n"); [fh.write("%.4f,%.6f\n" % (ti, vi)) for ti, vi in zip(t, v)]
    with open(os.path.join(PUB, "impedancia.csv"), "w") as fh:
        fh.write("f_Hz,modulo_kohm\n"); [fh.write("%.5g,%.6g\n" % (fi, zi)) for fi, zi in zip(f, zm)]
    json.dump({"R1": R1, "C1": C1, "R2": R2, "C2": C2, "rs": rs, "g": g}, open(os.path.join(DIR, "parametros.json"), "w"), indent=1)
    json.dump({"R1": R1, "C1": C1, "R2": R2, "C2": C2}, open(os.path.join(DIR, "verdad.json"), "w"), indent=1)
    if not os.path.exists(os.path.join(DIR, "config_verif.json")):
        json.dump({"s": 0.2}, open(os.path.join(DIR, "config_verif.json"), "w"))

if __name__ == "__main__":
    main()
