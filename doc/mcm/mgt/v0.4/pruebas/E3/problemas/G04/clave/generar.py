#!/usr/bin/env python3
# G04: cinetica A -> B -> C (primer orden, consecutiva). Tecnica 1: absorbancia = eA*A + eB*B + base.
# Tecnica 2: [C] directa en un rango tardio. Objetivo: [B] verdadera en 10 tiempos.
import json, os, numpy as np
K = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G04/publico"

def conc(t, A0, k1, k2):
    t = np.asarray(t, float)
    A = A0 * np.exp(-k1 * t)
    B = A0 * k1 / (k2 - k1) * (np.exp(-k1 * t) - np.exp(-k2 * t))
    C = A0 - A - B
    return A, B, C

def main():
    seed = int(open(os.path.join(K, "semilla.txt")).read().strip())
    r = np.random.default_rng(seed)
    A0 = round(float(r.uniform(0.8, 1.2)), 3)
    k1 = float(r.uniform(0.035, 0.06))
    k2 = float(r.uniform(0.012, 0.022))
    eA = float(r.uniform(0.8, 1.6)); eB = float(r.uniform(0.35, 0.6)) * eA
    base = float(r.uniform(0.04, 0.15))
    t1 = np.linspace(0, 25, 26) + np.r_[0, r.uniform(-0.2, 0.2, 25)]
    A, B, C = conc(t1, A0, k1, k2)
    s1 = eA * A + eB * B + base
    s1 = s1 + r.normal(0, 0.003 * eA * A0, len(t1))
    t2 = np.sort(r.uniform(18, 150, 26))
    _, _, C2 = conc(t2, A0, k1, k2)
    c2 = C2 + r.normal(0, 0.004 * A0, len(t2))
    tz = np.array([2, 5, 8, 12, 30, 60, 100, 160, 220, 300], float)
    _, Bz, _ = conc(tz, A0, k1, k2)
    os.makedirs(PUB, exist_ok=True)
    with open(os.path.join(PUB, "tecnica_1.csv"), "w") as f:
        f.write("t_min,absorbancia\n")
        for a, b in zip(t1, s1): f.write(f"{a:.2f},{b:.5f}\n")
    with open(os.path.join(PUB, "tecnica_2.csv"), "w") as f:
        f.write("t_min,C_molL\n")
        for a, b in zip(t2, c2): f.write(f"{a:.2f},{b:.5f}\n")
    with open(os.path.join(PUB, "tiempos.csv"), "w") as f:
        f.write("id,t_min\n")
        for i, a in enumerate(tz): f.write(f"t{i+1:02d},{a:g}\n")
    with open(os.path.join(PUB, "condiciones.json"), "w") as f:
        json.dump({"A0_molL": A0}, f)
    json.dump({"A0": A0, "k1": k1, "k2": k2, "eA": eA, "eB": eB, "base": base},
              open(os.path.join(K, "parametros.json"), "w"), indent=1)
    with open(os.path.join(K, "B_real.csv"), "w") as f:
        f.write("id,t_min,B\n")
        for i, (a, b) in enumerate(zip(tz, Bz)): f.write(f"t{i+1:02d},{a:g},{b:.8f}\n")

if __name__ == "__main__":
    main()
