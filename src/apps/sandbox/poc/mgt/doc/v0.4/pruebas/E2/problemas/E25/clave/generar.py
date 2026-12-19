"""Generador del problema E25 (dos conjuntos que parecen del mismo sistema; tetralema). Lee la semilla
de semilla.txt (la crea con `secrets` si no existe) y escribe los datos públicos y la clave.

Verdad oculta de esta instancia: dos mecanismos independientes (declaración correcta: "no").
  A (x en [0,5, 4]):  y = α · x^p · exp(β (z − 20))            (efecto de z multiplicativo)
  B (x en [4,5, 10]): y = c0 + c1 · x + γ (z − 20)               (efecto de z aditivo, lineal en x)
Las constantes se eligen para que en la frontera (x ≈ 4,25, z = 20) ambos coincidan en valor, pendiente
en x (±20 %) y efecto de z (±20 %): localmente parecen la misma ley.
Ruido multiplicativo de 2 % en ambos. Puntos de predicción: en el terreno de A con z extrapolada
(32–42) y en el de B con x extrapolada (10–14) y z en 5–35. Verdad: valores sin ruido.
"""
import os, json, secrets
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E25/publico"
N_A = N_B = 60
M_A = M_B = 20
RUIDO = 0.02
XJ = 4.25
VERDAD_DECLARACION = "no"


def semilla():
    p = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(p):
        open(p, "w").write(str(secrets.randbits(63)))
    return int(open(p).read().strip())


def main():
    rng = np.random.default_rng(semilla())
    p = rng.uniform(1.4, 2.0); beta = rng.uniform(0.03, 0.05); alpha = rng.uniform(2.0, 6.0)
    yJ = alpha * XJ ** p
    c1 = p * yJ / XJ * rng.uniform(0.8, 1.0)
    c0 = yJ - c1 * XJ
    gamma = beta * yJ * rng.uniform(0.85, 1.15)
    fA = lambda x, z: alpha * x ** p * np.exp(beta * (z - 20))
    fB = lambda x, z: c0 + c1 * x + gamma * (z - 20)
    xa = rng.uniform(0.5, 4.0, N_A); za = rng.uniform(10, 30, N_A)
    xb = rng.uniform(4.5, 10.0, N_B); zb = rng.uniform(10, 30, N_B)
    ya = fA(xa, za) * (1 + RUIDO * rng.standard_normal(N_A))
    yb = fB(xb, zb) * (1 + RUIDO * rng.standard_normal(N_B))
    pxa = rng.uniform(0.6, 4.0, M_A); pza = rng.uniform(32, 42, M_A)
    pxb = rng.uniform(10, 14, M_B); pzb = np.r_[rng.uniform(5, 10, M_B // 2), rng.uniform(30, 35, M_B - M_B // 2)]
    rng.shuffle(pzb)
    os.makedirs(PUB, exist_ok=True)
    for nombre, x, z, y in (("conjunto_A.csv", xa, za, ya), ("conjunto_B.csv", xb, zb, yb)):
        with open(os.path.join(PUB, nombre), "w") as fh:
            fh.write("x,z,y\n" + "".join(f"{a:.4f},{b:.3f},{c:.5f}\n" for a, b, c in zip(x, z, y)))
    with open(os.path.join(PUB, "puntos_prediccion.csv"), "w") as fh, open(os.path.join(AQUI, "verdad.csv"), "w") as fv:
        fh.write("id,terreno,x,z\n"); fv.write("id,terreno,x,z,y\n")
        for terreno, xs, zs, f in (("A", pxa, pza, fA), ("B", pxb, pzb, fB)):
            for k, (a, b) in enumerate(zip(xs, zs), 1):
                fh.write(f"{terreno}{k:02d},{terreno},{a:.4f},{b:.3f}\n")
                fv.write(f"{terreno}{k:02d},{terreno},{a:.4f},{b:.3f},{f(round(a, 4), round(b, 3)):.10g}\n")
    json.dump({"A": {"alpha": alpha, "p": p, "beta": beta}, "B": {"c0": c0, "c1": c1, "gamma": gamma},
               "x_frontera": XJ, "ruido_rel": RUIDO, "declaracion_verdadera": VERDAD_DECLARACION},
              open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
