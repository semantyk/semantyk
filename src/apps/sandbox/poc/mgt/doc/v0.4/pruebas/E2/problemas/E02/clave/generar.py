"""Generador del problema E02 (dos estaciones: deriva oculta y huecos). Todo sale de semilla.txt.

Modelo oculto (730 días, t = 0..729)
- Serie verdadera: s(t) = μ + A1·sen(2πt/365 + φ) + anomalía AR(1) (φ_ar = 0,8, σ = 0,9 °C).
- Estación A (casi completa, faltan ~2 % de días): a = s + δ0 + d·t + ruido (σ_A = 0,05 °C).
  Deriva lineal oculta: d·729 en [2,0; 2,6] °C, δ0 en [0; 0,2] °C con el mismo signo que d.
- Estación B (≈ 55 % de días; huecos en bloques de 4 a 40 días): b = s + β_B + ruido (σ_B = 0,15 °C),
  β_B constante oculto, |β_B| en [0,3; 0,8].
- Días de referencia: 5 visitas con un patrón (σ_r = 0,03 °C), todas en los primeros 60 días y en días
  en que A y B midieron.
- Zona oculta: 40 días al azar entre los huecos de B (A sí midió). Verdad = s(t).
"""
import os, sys, json, secrets, shutil
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PID = "E02"
PUB_OFICIAL = f"/mnt/project-files/mgt/pruebas/E2/problemas/{PID}/publico"
META = {"id": PID, "familia": "dos estaciones: deriva y huecos", "clase": "reconciliacion",
        "adversarial": True, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"}
METRICA = {"error": "absoluto", "norma": 1.0, "escala": 0.8}
N = 730


def construir(semilla):
    rng = np.random.default_rng(semilla)
    t = np.arange(N)
    mu, A1, fase = rng.uniform(12, 22), rng.uniform(4, 8), rng.uniform(0, 2 * np.pi)
    an = np.zeros(N)
    for i in range(1, N):
        an[i] = 0.8 * an[i - 1] + 0.9 * np.sqrt(1 - 0.64) * rng.standard_normal()
    s = mu + A1 * np.sin(2 * np.pi * t / 365 + fase) + an
    signo = rng.choice([-1, 1])
    d = signo * rng.uniform(2.0, 2.6) / (N - 1)
    d0 = signo * rng.uniform(0.0, 0.2)
    bB = rng.choice([-1, 1]) * rng.uniform(0.3, 0.8)
    a = s + d0 + d * t + 0.05 * rng.standard_normal(N)
    b = s + bB + 0.15 * rng.standard_normal(N)
    hayA = rng.random(N) > 0.02
    hayB = np.ones(N, bool)
    i = int(rng.integers(0, 10))
    while i < N:                      # alterna tramos con datos y huecos de 4 a 40 días
        i += int(rng.integers(8, 45))
        L = int(rng.integers(4, 41))
        hayB[i:i + L] = False
        i += L
    # referencias: 6 días con A y B en los primeros 240
    cand = np.where(hayA & hayB & (t < 60) & (t > 3))[0]
    ref = np.sort(rng.choice(cand, 5, replace=False))
    r = s[ref] + 0.03 * rng.standard_normal(5)
    # zona oculta: 40 días con A y sin B
    candz = np.where(hayA & ~hayB)[0]
    zona = np.sort(rng.choice(candz, 40, replace=False))
    par = {"mu": mu, "A1": A1, "fase": fase, "deriva_por_dia": d, "delta0": d0, "sesgo_B": bB,
           "sigma_A": 0.05, "sigma_B": 0.15, "sigma_ref": 0.03, "frac_B": float(hayB.mean()), "metrica": METRICA}
    return par, t, s, a, b, hayA, hayB, ref, r, zona


def escribir(semilla, pub, clave):
    par, t, s, a, b, hayA, hayB, ref, r, zona = construir(semilla)
    os.makedirs(pub, exist_ok=True)
    shutil.copy(os.path.join(AQUI, "enunciado.md"), os.path.join(pub, "enunciado.md"))
    with open(os.path.join(pub, "estaciones.csv"), "w") as fh:
        fh.write("dia,A,B\n")
        for i in t:
            fa = f"{a[i]:.3f}" if hayA[i] else ""
            fb = f"{b[i]:.3f}" if hayB[i] else ""
            fh.write(f"{i},{fa},{fb}\n")
    with open(os.path.join(pub, "referencias.csv"), "w") as fh:
        fh.write("dia,valor_patron\n" + "".join(f"{i},{v:.3f}\n" for i, v in zip(ref, r)))
    ids = [f"d{i:03d}" for i in zona]
    with open(os.path.join(pub, "zona_x.csv"), "w") as fh:
        fh.write("id,dia\n" + "".join(f"{k},{i}\n" for k, i in zip(ids, zona)))
    with open(os.path.join(clave, "zona_real.csv"), "w") as fh:
        fh.write("id,y\n" + "".join(f"{k},{s[i]:.6f}\n" for k, i in zip(ids, zona)))
    json.dump(par, open(os.path.join(clave, "parametros.json"), "w"), indent=1)
    yt = a[zona] - par["delta0"] - par["deriva_por_dia"] * zona
    json.dump({"y": {k: float(v) for k, v in zip(ids, yt)}, "sd": {k: 0.05 for k in ids},
               "nota": "testigo: A menos la deriva lineal verdadera (oráculo de δ0 y d)."},
              open(os.path.join(clave, "testigo.json"), "w"), indent=1)
    if pub == PUB_OFICIAL:
        json.dump(META, open(os.path.join(os.path.dirname(pub), "meta.json"), "w"), ensure_ascii=False, indent=1)


def main():
    ruta = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(ruta):
        open(ruta, "w").write(str(secrets.randbits(63)))
    escribir(int(open(ruta).read().strip()), PUB_OFICIAL, AQUI)


if __name__ == "__main__":
    if len(sys.argv) == 4:
        escribir(int(sys.argv[1]), sys.argv[2], sys.argv[3])
    else:
        main()
