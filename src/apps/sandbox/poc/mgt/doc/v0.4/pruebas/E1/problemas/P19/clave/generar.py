"""Generador del problema S07 (instancia nueva del generador de M07) (se ejecuta una sola vez). Elige con `secrets` los parámetros ocultos,
escribe los datos públicos en ../publico/ y la clave (parámetros, verdad, testigo) en esta carpeta.

Modelo oculto: caminante en {0, …, L}; en cada paso avanza con prob. a, retrocede con prob. b = g·a y se
queda con prob. 1 − a − b; en 0 el retroceso se convierte en quedarse (reflejante); L es absorbente.
y(L) = tiempo medio de primer paso de 0 a L (exacto):
    y(L) = [ L − g (1 − g^L) / (1 − g) ] / (a − b).
Fuente A (micro): y exacta en L = 3..15 con ruido multiplicativo de 0,5 %.
Fuente B (macro): y exacta en L = 400..2000 multiplicada por (1 + sesgo), sesgo constante oculto en
[8 %, 20 %], con ruido de 0,5 %. Zona oculta: L = 30..150; verdad = y exacta.
"""
import os, json, secrets
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(AQUI, "..", "publico")
L_A = list(range(3, 16))
L_B = list(range(400, 2001, 100))
L_ZONA = list(range(30, 151, 10))
RUIDO = 0.005


def y_exacta(L, a, g):
    L = np.asarray(L, dtype=float)
    return (L - g * (1 - g ** L) / (1 - g)) / (a * (1 - g))


def main():
    rnd = secrets.SystemRandom()
    g = round(rnd.uniform(0.92, 0.95), 5)
    a = round(rnd.uniform(0.20, 0.90 / (1 + g)), 4)
    sesgo = round(rnd.uniform(0.08, 0.20), 4)
    semilla = secrets.randbits(63)
    rng = np.random.default_rng(semilla)
    yA = y_exacta(L_A, a, g) * (1 + RUIDO * rng.standard_normal(len(L_A)))
    yB = y_exacta(L_B, a, g) * (1 + sesgo) * (1 + RUIDO * rng.standard_normal(len(L_B)))
    os.makedirs(PUB, exist_ok=True)
    for nombre, Ls, ys in (("fuente_A.csv", L_A, yA), ("fuente_B.csv", L_B, yB)):
        with open(os.path.join(PUB, nombre), "w") as fh:
            fh.write("L,y\n" + "".join(f"{L},{y:.6g}\n" for L, y in zip(Ls, ys)))
    with open(os.path.join(PUB, "zona_x.csv"), "w") as fh:
        fh.write("L\n" + "".join(f"{L}\n" for L in L_ZONA))
    real = y_exacta(L_ZONA, a, g)
    with open(os.path.join(AQUI, "zona_real.csv"), "w") as fh:
        fh.write("L,y\n" + "".join(f"{L},{y:.10g}\n" for L, y in zip(L_ZONA, real)))
    json.dump({"y": {str(L): float(f"{y:.10g}") for L, y in zip(L_ZONA, real)},
               "nota": "testigo: modelo micro exacto con los parámetros ocultos; la fuente B tiene un sesgo multiplicativo constante."},
              open(os.path.join(AQUI, "testigo.json"), "w"), ensure_ascii=False, indent=1)
    json.dump({"avance": a, "retroceso": round(g * a, 6), "quedarse": round(1 - a - g * a, 6), "g": g,
               "sesgo_B": sesgo, "L_A": L_A, "L_B": L_B, "L_zona": L_ZONA, "ruido": RUIDO},
              open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)
    open(os.path.join(AQUI, "semilla.txt"), "w").write(str(semilla))


if __name__ == "__main__":
    main()
