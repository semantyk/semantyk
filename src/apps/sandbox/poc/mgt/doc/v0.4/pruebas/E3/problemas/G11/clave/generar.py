"""G11: resonancias en tubos (cerrado-abierto y abierto-abierto) con corrección de extremo común."""
import json, os, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E3/problemas/G11/publico"

def frec(tipo, n, L, r, T, c0, beta):
    c = c0 * np.sqrt((T + 273.15) / 273.15)
    if tipo == "cerrado":
        return (2 * n - 1) * c / (4 * (L + beta * r))
    return n * c / (2 * (L + 2 * beta * r))

def main():
    seed = int(open(os.path.join(D, "semilla.txt")).read().strip())
    rng = np.random.default_rng(seed)
    c0 = rng.uniform(300, 360); beta = rng.uniform(0.55, 0.70); ruido = 0.0015
    epsA = rng.choice([-1, 1]) * rng.uniform(0.010, 0.020)   # cero de la escala del émbolo (montaje A)
    os.makedirs(PUB, exist_ok=True)
    for tipo, radios, Lr, nm, arch in (("cerrado", (0.008, 0.012), (0.40, 0.90), 45, "montaje_A.csv"),
                                       ("abierto", (0.016, 0.022), (0.50, 1.10), 45, "montaje_B.csv")):
        with open(os.path.join(PUB, arch), "w") as f:
            f.write("medicion,radio_m,longitud_m,temperatura_C,modo,frecuencia_Hz\n")
            for j in range(nm):
                r = radios[j % 2]; L = rng.uniform(*Lr); T = rng.uniform(12, 28); n = int(rng.integers(1, 5))
                Lv = L + (epsA if tipo == "cerrado" else 0.0)   # A registra la lectura de la escala, no la longitud real
                fr = frec(tipo, n, Lv, r, T, c0, beta) * (1 + rng.normal(0, ruido))
                f.write(f"{arch[8]}{j+1:02d},{r:.3f},{L:.4f},{T:.1f},{n},{fr:.2f}\n")
    ids, y = [], {}
    with open(os.path.join(PUB, "consultas.csv"), "w") as f:
        f.write("id,tipo,radio_m,longitud_m,temperatura_C,modo\n")
        for j in range(12):
            tipo = "cerrado" if j % 2 == 0 else "abierto"
            r = rng.uniform(0.030, 0.050); L = rng.uniform(0.10, 0.22); T = rng.uniform(4, 36); n = int(rng.integers(1, 4))
            i = f"q{j+1:02d}"; ids.append(i); y[i] = float(frec(tipo, n, L, r, T, c0, beta))
            f.write(f"{i},{tipo},{r:.3f},{L:.4f},{T:.1f},{n}\n")
    json.dump({"c0_m_s": c0, "beta_por_extremo_abierto": beta, "ruido_rel": ruido, "epsA_m": epsA,
               "modelo": "cerrado: (2n-1)c/(4(L+beta r)); abierto: n c/(2(L+2 beta r)); c=c0 sqrt(T/273.15)"},
              open(os.path.join(D, "parametros.json"), "w"), indent=1)
    json.dump({"ids": ids, "y": y, "escala": 0.10}, open(os.path.join(D, "verdad.json"), "w"), indent=1)
    if os.path.exists(os.path.join(D, "enunciado.md")):
        open(os.path.join(PUB, "enunciado.md"), "w", encoding="utf-8").write(open(os.path.join(D, "enunciado.md"), encoding="utf-8").read())

if __name__ == "__main__":
    main()
