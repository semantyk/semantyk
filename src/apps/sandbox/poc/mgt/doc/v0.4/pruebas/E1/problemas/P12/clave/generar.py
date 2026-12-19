"""Generador del problema M06 (se ejecuta una sola vez). Elige con `secrets` las familias y parámetros
ocultos, escribe los datos públicos en ../publico/ y la clave (parámetros, verdad, testigo) aquí.
- Datos públicos: espera media simulada (10⁷ unidades por punto) a cargas bajas y altas; 200 muestras de U y de V.
- Verdad de la zona: simulación de Lindley con 10⁸ unidades por punto (semilla propia).
- Testigo: simulación de Lindley con 2·10⁶ unidades por punto, semilla fija independiente.
"""
import os, json, secrets
import numpy as np
from sistema import generador, espera_media

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(AQUI, "..", "publico")
BAJO = [0.05, 0.08, 0.11, 0.15]
ALTO = [0.90, 0.92, 0.94, 0.95]
ZONA = [round(0.30 + 0.05 * i, 2) for i in range(11)]
N_PUB, N_VERDAD, N_TESTIGO, N_MUESTRA = 10_000_000, 100_000_000, 2_000_000, 200
SEMILLA_TESTIGO = 20261215


def main():
    rnd = secrets.SystemRandom()
    if rnd.random() < 0.5:
        U = {"familia": "erlang", "parametro": rnd.randint(12, 20)}
    else:
        U = {"familia": "lognormal", "parametro": round(rnd.uniform(0.20, 0.28), 3)}
    V = {"familia": "mezcla", "parametro": {"pi": round(rnd.uniform(0.15, 0.30), 3),
                                             "m2": round(rnd.uniform(1.8, 2.2), 3),
                                             "sigma": round(rnd.uniform(0.04, 0.08), 3)}}
    semilla = secrets.randbits(63)
    rng = np.random.default_rng(semilla)
    gU, gV = generador(U), generador(V)
    cal = 100_000
    os.makedirs(PUB, exist_ok=True)
    for nombre, cargas in (("regimen_bajo.csv", BAJO), ("regimen_alto.csv", ALTO)):
        with open(os.path.join(PUB, nombre), "w") as fh:
            fh.write("rho,y\n")
            for r in cargas:
                fh.write(f"{r},{espera_media(gU, gV, r, N_PUB, rng, calentamiento=cal):.5g}\n")
    for nombre, col, g in (("muestra_u.csv", "u", gU), ("muestra_v.csv", "v", gV)):
        with open(os.path.join(PUB, nombre), "w") as fh:
            fh.write(f"{col}\n" + "".join(f"{z:.5g}\n" for z in g(rng, N_MUESTRA)))
    with open(os.path.join(PUB, "zona_x.csv"), "w") as fh:
        fh.write("rho\n" + "".join(f"{r}\n" for r in ZONA))
    with open(os.path.join(AQUI, "zona_real.csv"), "w") as fh:
        fh.write("rho,y\n")
        for r in ZONA:
            fh.write(f"{r},{espera_media(gU, gV, r, N_VERDAD, rng, calentamiento=cal):.8g}\n")
    rt = np.random.default_rng(SEMILLA_TESTIGO)
    with open(os.path.join(AQUI, "testigo.csv"), "w") as fh:
        fh.write("rho,y\n")
        for r in ZONA:
            fh.write(f"{r},{espera_media(gU, gV, r, N_TESTIGO, rt, calentamiento=cal):.8g}\n")
    json.dump({"U": U, "V": V, "bajo": BAJO, "alto": ALTO, "zona": ZONA, "n_publico": N_PUB,
               "n_verdad": N_VERDAD, "n_testigo": N_TESTIGO, "semilla_testigo": SEMILLA_TESTIGO,
               "calentamiento": cal}, open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)
    open(os.path.join(AQUI, "semilla.txt"), "w").write(str(semilla))


if __name__ == "__main__":
    main()
