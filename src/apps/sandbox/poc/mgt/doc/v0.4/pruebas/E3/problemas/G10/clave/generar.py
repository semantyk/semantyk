"""G10: dos bitácoras de tránsito A<->B; el reloj de B tiene desfase y deriva."""
import json, os, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G10/publico"

def main():
    seed = int(open(os.path.join(D, "semilla.txt")).read().strip())
    rng = np.random.default_rng(seed)
    h = rng.uniform(80, 100); k = rng.uniform(1.0, 1.8); m = rng.uniform(0.10, 0.14)
    c = rng.choice([-1, 1]) * rng.uniform(4, 8)           # min
    r = -rng.uniform(1.2, 1.8)                           # min/día
    sig = 2.0
    T = lambda L: h + k * L + m * L ** 2
    off = lambda t_min: c + r * t_min / 1440.0            # reloj_B - reloj_A
    os.makedirs(PUB, exist_ok=True)
    rows = {}
    for dir_, n in (("AB", 220), ("BA", 220)):
        t0 = np.sort(rng.uniform(0, 25, n)) * 1440 + rng.uniform(0, 600, n)
        frac = (t0 / 1440) / 25
        L = (3 + 12 * frac) if dir_ == "AB" else (2 + 13 * frac ** 1.4)
        L = np.clip(L + rng.normal(0, 1.0, n), 1.5, 18.5)
        tt = T(L) + rng.normal(0, sig, n)
        t1 = t0 + tt
        if dir_ == "AB":
            sal = t0; lle = t1 + off(t1)
        else:
            sal = t0 + off(t0); lle = t1
        rows[dir_] = (sal, lle, L)
        with open(os.path.join(PUB, f"bitacora_{dir_}.csv"), "w") as f:
            f.write("envio,carga_t,salida_reloj_origen,llegada_reloj_destino\n")
            for j in range(n):
                f.write(f"{dir_}{j+1:03d},{L[j]:.2f},{sal[j]:.1f},{lle[j]:.1f}\n")
    # consultas: futuras, carga contraria a la tendencia de cada bitácora
    ids, qd, qt, qL = [], [], [], []
    days = rng.uniform(30, 42, 12); days.sort()
    Ls = np.array([2.5, 4.0, 6.0, 9.0, 12.0, 16.5])
    LsAB = rng.permutation(Ls) + rng.uniform(-0.5, 0.5, 6)
    LsBA = rng.permutation(Ls) + rng.uniform(-0.5, 0.5, 6)
    y = {}
    for j in range(12):
        d = "AB" if j % 2 == 0 else "BA"
        L = (LsAB if d == "AB" else LsBA)[j // 2]
        t = days[j] * 1440
        reg = T(L) + (off(t + T(L)) if d == "AB" else -off(t))
        i = f"q{j+1:02d}"; ids.append(i); qd.append(d); qt.append(t); qL.append(L); y[i] = float(reg)
    with open(os.path.join(PUB, "consultas.csv"), "w") as f:
        f.write("id,sentido,carga_t,salida_reloj_A\n")
        for i, d, t, L in zip(ids, qd, qt, qL):
            f.write(f"{i},{d},{L:.2f},{t:.1f}\n")
    json.dump({"h": h, "k": k, "m": m, "c": c, "r_min_por_dia": r, "sigma": sig},
              open(os.path.join(D, "parametros.json"), "w"), indent=1)
    json.dump({"ids": ids, "y": y, "escala": 0.05, "norm": "media"}, open(os.path.join(D, "verdad.json"), "w"), indent=1)

ENUNCIADO = open(os.path.join(D, "enunciado.md"), encoding="utf-8").read() if os.path.exists(os.path.join(D, "enunciado.md")) else None

if __name__ == "__main__":
    main()
    if ENUNCIADO:
        open(os.path.join(PUB, "enunciado.md"), "w", encoding="utf-8").write(ENUNCIADO)
