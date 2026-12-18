"""Generador del problema E23 (sistema lineal visto por un sensor que satura). Lee la semilla de
semilla.txt (la crea con `secrets` si no existe) y escribe los datos públicos y la clave.

Modelo oculto (Wiener): z[n] = G·(b0·u[n−k] + b1·u[n−k−1]) − a1·z[n−1] − a2·z[n−2] (2.º orden, polos
r·e^{±iθ}, retardo k, ganancia estática G); lectura y[n] = S·h(z[n]/S) + ruido, con
h(v) = v / (1 + |v|^p)^{1/p} (saturación suave, p oculto). Todos los registros parten del reposo.
Entrenamiento: 6 registros con amplitudes moderadas (|z|/S hasta ≈ 0,4–1,3).
Prueba: 3 registros con entradas más grandes (|z|/S hasta ≈ 2,5–4); la verdad es la lectura sin ruido.
"""
import os, json, secrets
import numpy as np
from scipy.signal import lfilter

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E23/publico"
N_ENT, L_ENT = 6, 600
N_PRU, L_PRU = 3, 400
RUIDO = 0.01   # relativo a S


def semilla():
    p = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(p):
        open(p, "w").write(str(secrets.randbits(63)))
    return int(open(p).read().strip())


def h(v, p):
    return v / (1 + np.abs(v) ** p) ** (1 / p)


def sistema(u, par):
    b = np.r_[np.zeros(par["k"]), par["G"] * np.array(par["b"])]
    return lfilter(b, [1, par["a1"], par["a2"]], u)


def entrada(rng, n, amp):
    fc = rng.uniform(0.04, 0.15)
    e = rng.standard_normal(n + 200)
    bb = np.ones(int(round(1 / fc))) / round(1 / fc)
    u = np.convolve(e, bb, mode="same")[100:100 + n]
    u += 0.3 * np.sin(2 * np.pi * rng.uniform(0.005, 0.03) * np.arange(n) + rng.uniform(0, 6.28))
    u[:5] *= np.linspace(0, 1, 5)
    return amp * u / np.max(np.abs(u))


def main():
    rng = np.random.default_rng(semilla())
    r = rng.uniform(0.75, 0.9); th = rng.uniform(0.25, 0.6)
    a1, a2 = -2 * r * np.cos(th), r * r
    b0 = rng.uniform(0.5, 1.0); b1 = rng.uniform(-0.3, 0.5)
    dc = (b0 + b1) / (1 + a1 + a2)
    par = {"r": r, "theta": th, "a1": a1, "a2": a2, "b": [b0 / dc, b1 / dc], "k": int(rng.integers(1, 4)),
           "G": rng.uniform(0.8, 2.5), "S": rng.uniform(1.0, 3.0), "p": rng.uniform(1.6, 3.2)}
    S = par["S"]

    def registro(pico_obj):
        u = entrada(rng, L_ENT if pico_obj < 2 else L_PRU, 1.0)
        z = sistema(u, par)
        u = u * pico_obj * S / np.max(np.abs(z))
        z = sistema(u, par)
        return u, z

    os.makedirs(PUB, exist_ok=True)
    picos_e = np.sort(rng.uniform(0.4, 1.3, N_ENT)); picos_e[-1] = rng.uniform(1.15, 1.35)
    rng.shuffle(picos_e)
    with open(os.path.join(PUB, "entrenamiento.csv"), "w") as fh:
        fh.write("registro,n,u,y\n")
        for i, pk in enumerate(picos_e):
            u, z = registro(pk)
            y = S * h(z / S, par["p"]) + RUIDO * S * rng.standard_normal(len(z))
            fh.write("".join(f"{i},{n},{u[n]:.6f},{y[n]:.6f}\n" for n in range(len(z))))
    picos_p = rng.uniform(2.5, 4.0, N_PRU)
    filas_pub, filas_real = [], []
    for i, pk in enumerate(picos_p):
        u, z = registro(pk)
        y = S * h(z / S, par["p"])
        for n in range(len(z)):
            filas_pub.append(f"{i},{n},{u[n]:.6f}\n")
            filas_real.append(f"{i},{n},{y[n]:.10g}\n")
    open(os.path.join(PUB, "prueba.csv"), "w").write("registro,n,u\n" + "".join(filas_pub))
    open(os.path.join(AQUI, "prueba_real.csv"), "w").write("registro,n,y\n" + "".join(filas_real))
    par.update({"picos_entrenamiento_z_sobre_S": picos_e.tolist(), "picos_prueba_z_sobre_S": picos_p.tolist(),
                "ruido_rel": RUIDO})
    json.dump(par, open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
